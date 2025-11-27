#!/bin/bash
# Complete setup script for SPYDER Books MCP

echo "🚀 SPYDER Books MCP Setup"

# Step 1: Server Setup
echo "1. Setting up EC2 server..."
ssh -i ~/.ssh/aws-ec2-key ubuntu@44.225.226.126 << 'REMOTE'
cd /home/ubuntu
# Copy intelligent_mcp_production.py here
python3 intelligent_mcp_production.py &
REMOTE

# Step 2: Configure Claude Desktop
echo "2. Configuring Claude Desktop..."
CONFIG_FILE="$HOME/Library/Application Support/Claude/claude_desktop_config.json"
cp code/client/claude_desktop_config.json "$CONFIG_FILE"

# Step 3: Restart Claude
echo "3. Restarting Claude..."
pkill -f "Claude" || true
sleep 2
open -a "Claude"

echo "✅ Setup complete!"
echo "Test with: 'Use search_books to find books about trading'"
