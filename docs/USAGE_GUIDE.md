# 📚 SPYDER Books MCP - Usage Guide

## 🎯 How to Use in Claude Desktop

### Basic Search
```
Use search_books to find information about momentum trading
```

### Specific Search with Limit
```
Use search_books with limit 20 to find books about deep learning
```

### Code Examples
```
Search my books for Python trading bot implementation with code examples
```

### Learning Path
```
Use search_books to find beginner books about algorithmic trading, then suggest a learning path
```

## 💡 Best Practices

1. **Be Explicit**: Always say "use search_books" or "search my books"
2. **Be Specific**: Include details like "with code" or "for beginners"
3. **Chain Searches**: Ask for multiple related searches in sequence
4. **Use Context**: Reference previous results for follow-up questions

## 🔧 Troubleshooting

### Check Connection
```
What MCP tools do you have available?
```

### If Not Connected
1. Restart Claude Desktop
2. Check server is running: `ssh ubuntu@44.225.226.126 'ps aux | grep mcp'`
3. Verify configuration in ~/Library/Application Support/Claude/claude_desktop_config.json

### Common Issues
- **No results**: Be more specific in your query
- **Tool not found**: Restart Claude Desktop
- **Timeout**: Check EC2 server is running
