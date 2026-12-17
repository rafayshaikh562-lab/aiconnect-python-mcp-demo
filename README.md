# AI Connect + Python MCP Server Demo

A lightweight, zero-dependency Python 3 Streamable HTTP MCP (Model Context Protocol) server integrated with TensorPass's `@tensorpass/aiconnect-elements` Web Component (`<aiconnect-chat>`).

## Features
- **Zero-Dependency Python Backend (`server.py`):** Uses Python's built-in `http.server` to serve both the static frontend and the JSON-RPC 2.0 `/api/mcp` endpoint (`initialize`, `tools/list`, `tools/call`).
- **Official AI Connect Web Component (`index.html`):** Loads `@tensorpass/aiconnect-elements@0.1` via jsDelivr and connects directly to the local MCP server via `mcp="/api/mcp"`.
- **Low-Memory Footprint:** Runs cleanly under 30 MB RAM without heavy external frameworks.

## Quickstart
1. Run the Python server:
   ```bash
   python server.py
   ```
2. Open `http://localhost:8080` in your browser.
