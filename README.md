# mcp-fundamentals

A small practice project for learning the [Model Context Protocol (MCP)](https://modelcontextprotocol.io). It contains a single MCP server, built in Python, that exposes two search tools over a dummy dataset. The server talks to clients over stdio.

## Project structure

| File | Purpose |
|---|---|
| `mcp_server.py` | The MCP server ("General Services") and its tool definitions |
| `mcp.json` | Client config that registers the server as `employee-search` over stdio |
| `.venv/` | Local Python virtual environment (not tracked in git) |

## Tools

Both tools fetch JSON from `jsonconsole.com` on each call and do a case-insensitive substring match on the name.

| Tool | Title | Parameters | Description |
|---|---|---|---|
| `search_employee` | Search employees | `emp_name: str`, `limit: int = 5` | Returns employees whose name contains `emp_name` |
| `search_products` | search products | `product_name: str`, `limit: int = 10` | Returns products whose name contains `product_name` |

- Employees come from `https://jsonconsole.com/api/employees.json`.
- Products come from `https://jsonconsole.com/api/products.json`.

Example product result:

```json
{"id": 1, "name": "Ultra-Light Mouse", "sku": "SKU-1001", "category": "electronics",
 "price": 240.67, "currency": "USD", "stock": 23, "rating": 3.2,
 "tags": ["budget", "sale"], "inStock": true}
```

## Requirements

- Python 3.15 (the `.venv` was created with it)
- The `mcp` package, which provides `mcp.server.MCPServer`
- `httpx2`, the HTTP client used to call the data API
- Internet access, because the data is fetched live

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install mcp httpx2
```

## Running

The server uses the stdio transport, so an MCP client normally launches it for you. To start it by hand:

```powershell
python mcp_server.py
```

## Connecting a client

`mcp.json` registers the server:

```json
{
  "mcpServers": {
    "employee-search": {
      "command": "python",
      "args": ["mcp_server.py"],
      "type": "stdio"
    }
  }
}
```

Point your MCP client (Claude Code, Claude Desktop, etc.) at this file, or copy the entry into its own config. Make sure `python` resolves to the virtual environment's interpreter, or use the full path to `.venv\Scripts\python.exe`.

## Notes

- `search_employee` is async and wraps fetch errors in a `RuntimeError`. `search_products` uses a blocking `httpx2.get` call inside an async tool, so it does not yet match the employee tool's error handling.
- Results are capped by `limit`, so a search can return fewer matches than exist.
- The data is a dummy dataset for learning and is not real employee or product data.
