# mcp-hct-logistics

[MCP](https://modelcontextprotocol.io/) server for **Hsinchu Logistics (HCT)** — query shipment / BLN data via the vendor **EDI WebService2** SOAP API (`QueryEDELNO_Json`). Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform).

[繁體中文說明](README.zh-TW.md)

## Features

- **stdio JSON-RPC** — standard MCP transport
- **SOAP 1.1** — reliable calls to `Service1.asmx` with `SOAPAction` (avoids fragile direct form posts)
- **Primary tool** — `query_bln_by_order_numbers`: one or more order numbers → parsed JSON from HCT
- **Tests** — `pytest` unit tests (mocked HTTP) plus a live `scripts/auth/test_connection.py`

## Requirements

- Python 3.10+
- [uv](https://docs.astral.sh/uv/) recommended
- HCT EDI **company** and **password** (see HCT API / EDI documentation)

## Quick start

```bash
uv sync
cp .env.example .env
# Edit .env — set HCT_COMPANY and HCT_PASSWORD

# Live SOAP check (uses .env.test first for vendor test account if you have no .env yet)
uv run python scripts/auth/test_connection.py

# Run MCP server
uv run --env-file .env python mcp_server.py
```

## Environment variables

| Variable | Description |
|----------|-------------|
| `HCT_COMPANY` | EDI company / account code |
| `HCT_PASSWORD` | EDI password |
| `HCT_SOAP_URL` | Optional. Default: `https://Hctrt.hct.com.tw/EDI_WebService2/Service1.asmx` |
| `HCT_SOAP_ACTION_QUERY_EDELNO_JSON` | Optional. Default: `http://tempuri.org/QueryEDELNO_Json` |
| `HCT_TEST_ORDER_NUMBER` | Optional. Sample order id for `scripts/auth/test_connection.py` |

`.env.test` contains vendor-published **test** credentials from the HCT API guide (safe for smoke tests); `.env` overrides when both are loaded.

## MCP tool

### `query_bln_by_order_numbers`

- **Parameters**: `order_numbers` (list of strings)
- **Returns**: `dict` with `success`, `data` (parsed JSON array/object from HCT), `order_numbers`, `request_json`

Response fields are defined by HCT (for example `success`, `edelno`, `epino`, `ErrMsg`).

## Project layout

```
mcp-hct-logistics/
├── app.py                      # FastMCP instance
├── mcp_server.py               # stdio entry
├── config/
│   ├── settings.py             # SOAP URL / SOAPAction defaults
│   └── env_loader.py           # optional .env / .env.test loader
├── auth/
│   └── hct_credentials.py      # HCT_COMPANY / HCT_PASSWORD
├── connectors/
│   └── hct_soap_client.py      # QueryEDELNO_Json SOAP client
├── tools/
│   └── hct_tools.py            # @mcp.tool definitions
├── scripts/auth/test_connection.py
└── tests/
```

## Development

```bash
uv sync --extra dev
uv run pytest tests/ -q
```

## Claude / Cursor

See `.mcp.json` for a sample `mcpServers` entry using `uv run mcp-hct-logistics`.

## License

MIT — see [LICENSE](LICENSE).
