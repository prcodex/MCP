# 🏗️ SPYDER Books MCP Architecture

## System Overview

```
┌─────────────────────┐
│   Claude Desktop    │
│  (User Interface)   │
└──────────┬──────────┘
           │
           │ MCP Protocol
           │
┌──────────▼──────────┐
│   npx mcp-remote    │
│  (Protocol Bridge)  │
│  stdio ←→ SSE       │
└──────────┬──────────┘
           │
           │ HTTP/SSE
           │
┌──────────▼──────────┐
│   EC2 Server        │
│ 44.225.226.126:3000 │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│ Intelligent MCP     │
│     Server          │
├─────────────────────┤
│ • Query Understanding│
│ • Hybrid Search     │
│ • Token Management  │
│ • Book Awareness    │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│     LanceDB         │
│  299 Books          │
│  65,635 Chunks      │
│  3072-dim Vectors   │
└─────────────────────┘
```

## Components

### 1. Claude Desktop
- User interface for interactions
- Sends queries via MCP protocol
- Displays search results

### 2. MCP Remote Bridge
- NPX package that bridges stdio to SSE
- Allows remote server connection
- Handles protocol translation

### 3. EC2 MCP Server
- Flask application on port 3000
- Implements MCP protocol over SSE
- Manages search operations

### 4. Intelligent Search Engine
- **Hybrid Search**: Metadata → Vectors
- **Query Understanding**: Intent extraction
- **Book Catalog**: Awareness system
- **Token Optimization**: Smart allocation

### 5. LanceDB
- Vector database with embeddings
- Book metadata and content
- 3072-dimensional vectors

## Data Flow

1. User types query in Claude Desktop
2. MCP protocol sends to npx bridge
3. Bridge forwards to EC2 server via SSE
4. Server processes with intelligent agent
5. Hybrid search queries LanceDB
6. Results formatted with awareness
7. Response sent back through chain
8. Claude displays formatted results

## Key Features

- **Sub-second search**: <752ms average
- **Intelligent ranking**: Relevance scoring
- **Token awareness**: Optimized for Claude
- **Book purposes**: Context for each result
- **Hybrid strategy**: Best of both worlds
