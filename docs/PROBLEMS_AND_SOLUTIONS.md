# 🔧 Problems We Faced and Solutions

## 1. OAuth Authentication Hell
**Problem**: Claude Connectors required full OAuth2 implementation
**Attempts**:
- Built OAuth server with Flask
- Implemented PKCE flow
- Created authorization endpoints
**Error**: "Invalid authorization", "No provider found"
**Solution**: Abandoned web connectors, used Claude Desktop with MCP

## 2. "MCP Working!" But No Results
**Problem**: Server confirmed search but didn't return actual data
**Code Issue**:
```python
# Wrong
"text": f"Searching for '{query}' in 65,635 books! (MCP Working!)"
```
**Solution**: Modified server to return actual book data

## 3. Wrong EC2 Instance
**Problem**: Connected to wrong instance (98.81.156.95)
**Error**: Permission denied (publickey)
**Solution**: Found correct ARGUS server at 44.225.226.126

## 4. Port 3000 Already in Use
**Problem**: Multiple processes binding to same port
**Error**: [Errno 98] address already in use
**Solution**:
```bash
sudo lsof -ti:3000 | xargs kill -9
```

## 5. Slow Vector Search
**Problem**: Pure vector search took 2-3 seconds
**Solution**: Hybrid search (metadata first, then vectors) = 752ms

## 6. No Book Awareness
**Problem**: Results were random chunks without context
**Solution**: Built catalog system with purposes and relationships

## 7. Token Overflow
**Problem**: 65,635 chunks exceeded Claude's 200k context
**Solution**: Intelligent agent with token budgeting

## 8. Zapier MCP Client Issues
**Problem**: 405 Method Not Allowed, OAuth failures
**Solution**: Direct EC2 MCP server without intermediaries
