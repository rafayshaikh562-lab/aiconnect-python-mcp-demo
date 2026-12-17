import json
from http.server import HTTPServer, SimpleHTTPRequestHandler

CATALOG = [
    {
        "id": "NEX-101",
        "name": "Async B2B Lead & MX Validation Pipeline",
        "category": "Data Automation",
        "runtime_ram": "120 MB",
        "summary": "Asynchronous Python + Playwright pipeline with DNS/MX verification and CSV export."
    },
    {
        "id": "NEX-102",
        "name": "Bitget Real-Time Webhook Execution Engine",
        "category": "FinTech API",
        "runtime_ram": "95 MB",
        "summary": "REST/WebSocket market listener with deterministic risk rules and Discord alerts."
    },
    {
        "id": "NEX-103",
        "name": "Automated PDF Intelligence Reporter",
        "category": "Reporting",
        "runtime_ram": "80 MB",
        "summary": "Aggregates structured JSON feeds into branded executive PDF reports via ReportLab."
    }
]

TOOLS = [
    {
        "name": "search_automation_modules",
        "description": "Search lightweight Python automation modules by keyword or category.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search keyword such as 'lead', 'webhook', 'PDF', or 'all'."
                }
            },
            "required": ["query"]
        }
    }
]


class AiConnectMcpHandler(SimpleHTTPRequestHandler):
    def _send_json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Accept, Mcp-Session-Id")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send_json({}, 200)

    def do_POST(self):
        if self.path != "/api/mcp":
            self._send_json({"error": "Not found"}, 404)
            return

        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8") if length else "{}"
        req = json.loads(raw)

        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params", {})

        if method == "initialize":
            self._send_json({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "nexora-python-mcp", "version": "1.0.0"}
                }
            })
        elif method == "notifications/initialized":
            self.send_response(202)
            self.end_headers()
        elif method == "tools/list":
            self._send_json({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"tools": TOOLS}
            })
        elif method == "tools/call":
            tool_name = params.get("name")
            args = params.get("arguments", {})
            if tool_name == "search_automation_modules":
                q = args.get("query", "").strip().lower()
                if not q or q == "all":
                    matches = CATALOG
                else:
                    matches = [
                        item for item in CATALOG
                        if q in item["name"].lower()
                        or q in item["category"].lower()
                        or q in item["summary"].lower()
                    ]
                self._send_json({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [
                            {"type": "text", "text": json.dumps(matches, indent=2)}
                        ]
                    }
                })
            else:
                self._send_json({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {tool_name}"}
                })
        else:
            self._send_json({
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Unsupported method: {method}"}
            })


if __name__ == "__main__":
    port = 8080
    print(f"Serving AI Connect + Python MCP server at http://localhost:{port}")
    HTTPServer(("127.0.0.1", port), AiConnectMcpHandler).serve_forever()
