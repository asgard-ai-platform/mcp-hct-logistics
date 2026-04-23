# Changelog

## [0.1.0] - 2026-04-23

### Added

- Initial **mcp-hct-logistics** MCP server for HCT EDI WebService2.
- SOAP 1.1 client for `QueryEDELNO_Json` with JSON extraction from `QueryEDELNO_JsonResult`.
- MCP tool `query_bln_by_order_numbers` (one or more order numbers).
- Credential helpers (`HCT_COMPANY`, `HCT_PASSWORD`) and `.env.test` with vendor-published test account.
- `scripts/auth/test_connection.py` for live endpoint verification.
- `pytest` suite with mocked HTTP.

### Removed

- Generic template connectors (REST/RSS/scraper/MQTT/GraphQL) and sample REST tools.
