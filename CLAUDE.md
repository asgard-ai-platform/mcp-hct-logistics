# MCP Server — HCT Logistics

## Overview

Production-oriented MCP server for **Hsinchu Logistics (HCT)** EDI WebService2. Tools call HCT’s published **SOAP 1.1** endpoints (not brittle form POSTs to `.asmx/Operation` URLs).

## Setup

```bash
uv sync
cp .env.example .env
# Set HCT_COMPANY and HCT_PASSWORD (see vendor API documentation)
```

Vendor-published test credentials are in `.env.test` for local smoke tests; `.env` overrides when both exist.

## Run

```bash
uv run --env-file .env python mcp_server.py
# or installed console script:
uv run --env-file .env mcp-hct-logistics
```

## Test

```bash
uv sync --extra dev
uv run pytest tests/ -q
uv run python scripts/auth/test_connection.py   # loads .env.test then .env; live SOAP
```

## Architecture

```
stdio (JSON-RPC 2.0)
  → mcp_server.py (imports tools to register @mcp.tool handlers)
    → app.py (FastMCP singleton)
      → tools/hct_tools.py
        → connectors/hct_soap_client.py (SOAP 1.1 + JSON extraction)
          → auth/hct_credentials.py (HCT_COMPANY / HCT_PASSWORD)
            → config/settings.py (endpoint + SOAPAction defaults)
```

### Key patterns

- **Singleton**: `app.py` defines `mcp = FastMCP("mcp-hct-logistics")`.
- **SOAP**: `QueryEDELNO_Json` with XML body; inner result is JSON in `QueryEDELNO_JsonResult`.
- **Credentials**: Environment variables only (`HCT_COMPANY`, `HCT_PASSWORD`).

### Adding a tool

1. Extend `connectors/hct_soap_client.py` (or add a sibling module) with a focused SOAP call.
2. Expose a typed `@mcp.tool()` in `tools/hct_tools.py` (or a new module under `tools/`).
3. Import the module from `mcp_server.py` if you split files.
4. Add unit tests under `tests/` and update docs if behavior is user-visible.

### Conventions

- English for code, docstrings, and tool descriptions.
- Prefer the SOAP connector — do not call `requests.post` directly from tool functions.
- Tools return `dict` (parsed structures and metadata).
- Use Pydantic `Field()` for parameter descriptions.
