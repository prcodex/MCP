#!/bin/bash
# Deployment script for SPYDER Books MCP Server

echo "🚀 Deploying Intelligent MCP Server"

# Kill any existing processes on port 3000
sudo lsof -ti:3000 | xargs kill -9 2>/dev/null || true

# Start the intelligent MCP server
cd /home/ubuntu
nohup python3 intelligent_mcp_production.py > mcp.log 2>&1 &

echo "✅ Server started on port 3000"
echo "📊 Logs: tail -f /home/ubuntu/mcp.log"
echo "🔍 Test: curl http://localhost:3000/sse -X POST -d '{\"method\":\"initialize\",\"id\":1}'"
