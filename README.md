# MCP HCT Logistics

[![PyPI version](https://img.shields.io/pypi/v/mcp-hct-logistics)](https://pypi.org/project/mcp-hct-logistics/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-hct-logistics)](https://pypi.org/project/mcp-hct-logistics/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-hct-logistics)](https://github.com/asgard-ai-platform/mcp-hct-logistics/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-hct-logistics)](https://github.com/asgard-ai-platform/mcp-hct-logistics/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-hct-logistics)](https://github.com/asgard-ai-platform/mcp-hct-logistics/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[繁體中文](README.zh-TW.md)

An MCP server for **Hsinchu Logistics (HCT)**, exposing `QueryEDELNO_Json` SOAP lookups over [Model Context Protocol (MCP)](https://modelcontextprotocol.io/).

## What This Does

- **One MCP tool** — query BLN / edelno results by customer order numbers
- **stdio JSON-RPC 2.0** — standard MCP transport protocol
- **`@mcp.tool()` decorator** — typed tool registration with structured dict output
- **SOAP 1.1 integration** — uses HCT's published WebService2 endpoint rather than brittle form posts
- **Vendor test credential workflow** — can load `.env.test` for smoke tests, then `.env` overrides locally
- **Live connectivity check** — verify the real SOAP call before wiring the server into Claude / Cursor

## Status

- **Vendor test credentials pending** — this MCP is still waiting for vendor-issued test credentials and has not yet been fully tested end-to-end.

## Quick Start

### Install

This package is not yet published on PyPI, so the commands below install directly from GitHub.

**Requirements**

- Python `3.10+`
- One of: `uv` (recommended) or `pip`
- HCT credentials (`HCT_COMPANY`, `HCT_PASSWORD`) for authenticated SOAP access

#### Option 1 — `uvx` (no install, runs on demand)

```bash
uvx --from git+https://github.com/asgard-ai-platform/mcp-hct-logistics.git mcp-hct-logistics
```

#### Option 2 — `pip` / `uv pip`

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-hct-logistics.git
# or
uv pip install git+https://github.com/asgard-ai-platform/mcp-hct-logistics.git
```

After install, the `mcp-hct-logistics` console script is available.

#### Option 3 — From source

```bash
git clone https://github.com/asgard-ai-platform/mcp-hct-logistics.git
cd mcp-hct-logistics
uv sync
cp .env.example .env
uv run --env-file .env mcp-hct-logistics
```

The server speaks MCP over stdio. Add it to your client of choice:

### Use with Claude Code

Add to your project's `.mcp.json`:

```json
{
  "mcpServers": {
    "hct-logistics": {
      "command": "uv",
      "args": ["run", "mcp-hct-logistics"],
      "cwd": "${PWD}",
      "env": {
        "PYTHONPATH": "${PWD}",
        "HCT_COMPANY": "your_company_code",
        "HCT_PASSWORD": "your_password"
      }
    }
  }
}
```

### Use with Claude Desktop

`~/Library/Application Support/Claude/claude_desktop_config.json` (macOS)
or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

```json
{
  "mcpServers": {
    "hct-logistics": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-hct-logistics.git", "mcp-hct-logistics"],
      "env": {
        "HCT_COMPANY": "your_company_code",
        "HCT_PASSWORD": "your_password",
        "HCT_SOAP_URL": "https://.../WebService2.asmx"
      }
    }
  }
}
```

### Use with Cursor

`~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "hct-logistics": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-hct-logistics.git", "mcp-hct-logistics"],
      "env": {
        "HCT_COMPANY": "your_company_code",
        "HCT_PASSWORD": "your_password"
      }
    }
  }
}
```

### Environment Variables

| Variable | Effect |
|---|---|
| `HCT_COMPANY` | HCT company code used for SOAP authentication. |
| `HCT_PASSWORD` | Password used for SOAP authentication. |
| `HCT_SOAP_URL` | Optional override for the HCT SOAP endpoint. |
| `HCT_SOAP_ACTION_QUERY_EDELNO_JSON` | Optional override for the SOAPAction header. |
| `HCT_TEST_ORDER_NUMBER` | Test order number used by `scripts/auth/test_connection.py`. |

MCP servers are launched by the MCP client, not by your shell — exporting a variable in `~/.zshrc` or `~/.bashrc` **will not** reach the server. Put variables in the client config's `env` block and restart the client after editing.

## Tools (1)

| Tool | Description |
|---|---|
| `query_bln_by_order_numbers` | Query HCT `QueryEDELNO_Json` with one or more `order_numbers`. Returns parsed vendor JSON in `data` and usually includes fields such as `success`, `edelno`, `epino`, or `ErrMsg` depending on HCT's response. |

## Example Tool Usage

> **You:** Check whether this HCT order number has a BLN yet.

**AI call:** `hct-logistics - query_bln_by_order_numbers (MCP)(order_numbers: ["DEMO-ORDER-001"])`

```json
{
  "success": true,
  "data": [
    {
      "order_number": "DEMO-ORDER-001",
      "edelno": "1234567890",
      "epino": "HCT001"
    }
  ]
}
```

**Result:** The SOAP call succeeded and returned the parsed HCT data for the requested order number.

> **You:** Query multiple customer orders in one call.

**AI call:** `hct-logistics - query_bln_by_order_numbers (MCP)(order_numbers: ["ORDER-A", "ORDER-B"])`

```json
{
  "success": true,
  "data": [
    {
      "order_number": "ORDER-A",
      "edelno": "1234567890"
    },
    {
      "order_number": "ORDER-B",
      "ErrMsg": "Not found"
    }
  ]
}
```

**Result:** HCT can return mixed outcomes per order number, so inspect each row in `data` instead of assuming the whole batch is identical.

## Project Structure

```text
mcp-hct-logistics/
├── app.py                       # FastMCP singleton
├── mcp_server.py                # Entry point (stdio transport)
├── config/settings.py           # SOAP endpoint and SOAPAction defaults
├── auth/hct_credentials.py      # HCT_COMPANY / HCT_PASSWORD loading
├── connectors/hct_soap_client.py # SOAP 1.1 request / response handling
├── tools/hct_tools.py           # query_bln_by_order_numbers
├── scripts/auth/test_connection.py
└── tests/
    ├── test_all_tools.py
    └── test_*                    # SOAP-focused tests
```

## Development

```bash
# Setup
uv sync
cp .env.example .env

# Live SOAP check
uv run --env-file .env python scripts/auth/test_connection.py

# Unit tests
uv sync --extra dev
uv run pytest tests/ -q

# Run server locally
uv run --env-file .env mcp-hct-logistics
```

See `scripts/auth/test_connection.py` for the end-to-end SOAP probe and `tests/test_all_tools.py` for tool registration / invocation checks.

## License

MIT License — see [LICENSE](LICENSE) for details.

## HCT Integration Notes & Disclaimer

This project targets **HCT's authenticated EDI SOAP service**. It is not a public anonymous endpoint.

> **Please note:** The `QueryEDELNO_Json` response schema comes from HCT and may include account-specific or workflow-specific fields. Treat the examples in this README as shape illustrations, not a strict guarantee that every tenant will see identical keys or values.

If the live SOAP check fails, verify credentials, endpoint URL, and whether your company code is authorized for the requested operation before assuming the MCP layer is at fault.
