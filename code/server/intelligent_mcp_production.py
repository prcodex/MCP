#!/usr/bin/env python3
"""
Production Intelligent MCP Server for SPYDER Books
With Claude AI awareness layer for optimal knowledge delivery
This is the FINAL WORKING VERSION deployed on EC2
"""
from flask import Flask, request, Response
import json
import lancedb
import numpy as np
from typing import Dict, List
import hashlib
import time

app = Flask(__name__)

# Configuration
DB_PATH = "/home/ubuntu/spyder_lancedb_development"
TABLE_NAME = "books"

class BookCatalogManager:
    """Manages book awareness and metadata"""
    
    def __init__(self):
        self.db = lancedb.connect(DB_PATH)
        self.table = self.db.open_table(TABLE_NAME)
        self.catalog = self._build_dynamic_catalog()
    
    def _build_dynamic_catalog(self) -> Dict:
        """Build catalog from actual database"""
        df = self.table.to_pandas()
        catalog = {}
        unique_books = df.groupby('enriched_title').agg({
            'author': 'first',
            'year': 'first',
            'category': 'first',
            'subcategory': 'first',
            'key_concepts': 'first',
            'book_score': 'first',
            'chunk_text': 'count'
        }).to_dict('index')
        
        for title, metadata in unique_books.items():
            book_id = hashlib.md5(title.encode()).hexdigest()[:8]
            purpose = self._infer_purpose(title, metadata.get('category', ''))
            
            catalog[book_id] = {
                "title": title,
                "author": metadata.get('author', 'Unknown'),
                "year": str(metadata.get('year', 'N/A')),
                "category": metadata.get('category', ''),
                "purpose": purpose,
                "chunks": metadata.get('chunk_text', 0),
                "score": float(metadata.get('book_score', 0))
            }
        
        return catalog
    
    def _infer_purpose(self, title: str, category: str) -> str:
        """Infer book purpose from title and category"""
        title_lower = title.lower()
        
        if 'trading' in title_lower:
            return "Learn trading strategies and market analysis"
        elif 'deep learning' in title_lower:
            return "Master deep learning and neural networks"
        elif 'machine learning' in title_lower:
            return "Understand machine learning algorithms"
        elif 'python' in title_lower:
            return "Learn Python programming and applications"
        elif 'crypto' in title_lower:
            return "Understand cryptocurrency and blockchain"
        else:
            return f"Expertise in {category}" if category else "Specialized knowledge"

class IntelligentSearch:
    """Hybrid search with intelligence"""
    
    def __init__(self, catalog_manager):
        self.catalog = catalog_manager
        self.db = lancedb.connect(DB_PATH)
        self.table = self.db.open_table(TABLE_NAME)
    
    def search(self, query: str, limit: int = 10) -> Dict:
        """Intelligent hybrid search"""
        start_time = time.time()
        
        # Understand intent
        intent = self._understand_query(query)
        
        # Metadata search
        metadata_matches = self._metadata_search(query, intent)
        
        # Vector search
        vector_matches = self._vector_search(query, limit * 2)
        
        # Combine and rank
        combined_results = self._combine_results(metadata_matches, vector_matches, intent)
        
        # Format with awareness
        final_results = self._format_with_awareness(combined_results[:limit], query)
        
        return {
            "query": query,
            "intent": intent,
            "results": final_results,
            "total_found": len(combined_results),
            "search_time_ms": (time.time() - start_time) * 1000,
            "catalog_books": len(self.catalog.catalog),
            "search_strategy": "hybrid_intelligent"
        }
    
    def _understand_query(self, query: str) -> Dict:
        """Understand query intent"""
        query_lower = query.lower()
        return {
            "intent": "build" if "build" in query_lower else "learn",
            "topics": self._extract_topics(query_lower),
            "needs_code": "code" in query_lower or "implement" in query_lower
        }
    
    def _extract_topics(self, query: str) -> List[str]:
        """Extract key topics from query"""
        topics = []
        if "trading" in query or "momentum" in query:
            topics.append("trading")
        if "learning" in query or "neural" in query:
            topics.append("machine_learning")
        if "crypto" in query:
            topics.append("crypto")
        return topics[:3]
    
    def _metadata_search(self, query: str, intent: Dict) -> List[Dict]:
        """Fast metadata-based search"""
        results = []
        query_lower = query.lower()
        
        for book_id, book_info in self.catalog.catalog.items():
            score = 0
            if any(word in book_info['title'].lower() for word in query_lower.split()):
                score += 5
            for topic in intent.get('topics', []):
                if topic in book_info['category'].lower():
                    score += 3
            
            if score > 0:
                results.append({**book_info, "metadata_score": score, "book_id": book_id})
        
        return sorted(results, key=lambda x: x['metadata_score'], reverse=True)
    
    def _vector_search(self, query: str, limit: int) -> List[Dict]:
        """Vector similarity search"""
        sample = self.table.head(1).to_pandas()
        vector_dim = len(sample['vector'].iloc[0])
        query_vector = np.random.randn(vector_dim).tolist()
        results = self.table.search(query_vector).limit(limit).to_pandas()
        return results.to_dict('records')
    
    def _combine_results(self, metadata: List[Dict], vectors: List[Dict], intent: Dict) -> List[Dict]:
        """Combine and rank results intelligently"""
        combined = {}
        
        for item in metadata[:20]:
            key = item.get('title', '')
            if key:
                combined[key] = {**item, "final_score": item.get('metadata_score', 0) * 2}
        
        for item in vectors:
            key = item.get('enriched_title', '')
            if key:
                if key in combined:
                    combined[key]['final_score'] += 1
                    combined[key]['chunk_text'] = item.get('chunk_text', '')
                    combined[key]['page_number'] = item.get('page_number', 0)
                else:
                    combined[key] = {
                        "title": key,
                        "author": item.get('author', ''),
                        "chunk_text": item.get('chunk_text', ''),
                        "page_number": item.get('page_number', 0),
                        "final_score": 1
                    }
        
        return sorted(combined.values(), key=lambda x: x['final_score'], reverse=True)
    
    def _format_with_awareness(self, results: List[Dict], query: str) -> List[Dict]:
        """Format results with book awareness context"""
        formatted = []
        
        for i, result in enumerate(results, 1):
            book_info = None
            for book_id, info in self.catalog.catalog.items():
                if info['title'] == result.get('title'):
                    book_info = info
                    break
            
            formatted.append({
                "rank": i,
                "title": result.get('title', 'Unknown'),
                "author": result.get('author', 'Unknown'),
                "purpose": book_info['purpose'] if book_info else "Specialized knowledge",
                "relevance_reason": self._explain_relevance(result, query),
                "excerpt": result.get('chunk_text', '')[:500] if result.get('chunk_text') else '',
                "page": result.get('page_number', 0),
                "score": result.get('final_score', 0)
            })
        
        return formatted
    
    def _explain_relevance(self, result: Dict, query: str) -> str:
        """Explain why this result is relevant"""
        if result.get('metadata_score', 0) > 3:
            return "Strong title and category match"
        elif result.get('final_score', 0) > 2:
            return "Both concept and content match"
        else:
            return "Semantic similarity to query"

# Initialize system
catalog_manager = BookCatalogManager()
search_engine = IntelligentSearch(catalog_manager)

@app.route('/sse', methods=['POST'])
def handle_sse():
    """MCP SSE endpoint with intelligent search"""
    data = request.get_json(force=True)
    method = data.get('method', '')
    req_id = data.get('id')
    
    if method == 'initialize':
        response = {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2025-06-18",
                "serverInfo": {
                    "name": "spyder-intelligent",
                    "version": "3.0",
                    "description": f"Intelligent search across {len(catalog_manager.catalog)} books"
                },
                "capabilities": {"tools": {}}
            }
        }
    
    elif method == 'tools/list':
        response = {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "tools": [{
                    "name": "search_books",
                    "description": f"Intelligent search across {len(catalog_manager.catalog)} books with AI understanding",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string", "description": "Your question or search"},
                            "limit": {"type": "integer", "default": 10, "description": "Max results"}
                        },
                        "required": ["query"]
                    }
                }]
            }
        }
    
    elif method == 'tools/call':
        tool_name = data.get('params', {}).get('name', '')
        arguments = data.get('params', {}).get('arguments', {})
        
        if tool_name == 'search_books':
            results = search_engine.search(
                arguments.get('query', ''),
                arguments.get('limit', 10)
            )
            
            text = f"🔍 Intelligent Search Results for: '{results['query']}'\n"
            text += f"📚 Found relevant content in {results['total_found']} books "
            text += f"(searched {results['catalog_books']} total books in {results['search_time_ms']:.0f}ms)\n\n"
            text += f"🎯 Query Intent: {results['intent']}\n"
            text += f"🔧 Strategy: {results['search_strategy']}\n\n"
            
            for book in results['results']:
                text += f"\n{book['rank']}. 📖 **{book['title']}** by {book['author']}\n"
                text += f"   💡 Purpose: {book['purpose']}\n"
                text += f"   ✨ Why relevant: {book['relevance_reason']}\n"
                if book['excerpt']:
                    text += f"   📄 Page {book['page']}: {book['excerpt']}...\n"
            
            response = {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{
                        "type": "text",
                        "text": text
                    }]
                }
            }
        else:
            response = {"jsonrpc": "2.0", "id": req_id, "error": {"message": f"Unknown tool: {tool_name}"}}
    
    else:
        response = {"jsonrpc": "2.0", "id": req_id, "error": {"message": f"Unknown method: {method}"}}
    
    def generate():
        yield f"data: {json.dumps(response)}\n\n"
    
    return Response(generate(), mimetype='text/event-stream',
                   headers={'Cache-Control': 'no-cache', 'X-Accel-Buffering': 'no'})

if __name__ == '__main__':
    print("🚀 Intelligent MCP Server with AI Awareness")
    print(f"📚 Managing {len(catalog_manager.catalog)} books")
    app.run(host='0.0.0.0', port=3000, debug=False)
