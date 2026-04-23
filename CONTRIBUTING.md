# Contributing

Thank you for contributing to **mcp-hct-logistics**.

## Setup

```bash
git clone https://github.com/asgard-ai-platform/mcp-hct-logistics.git
cd mcp-hct-logistics
uv sync --extra dev
cp .env.example .env
# Set HCT_COMPANY and HCT_PASSWORD for live tests
```

## Adding or changing tools

1. Implement SOAP / parsing logic in `connectors/` (keep tools thin).
2. Add `@mcp.tool()` handlers in `tools/hct_tools.py` (or a new module under `tools/`).
3. Register new tool modules in `mcp_server.py` with a side-effect import.
4. Add `pytest` coverage under `tests/` (prefer mocks; avoid flaky network in CI).
5. Run `uv run pytest tests/ -q` and `uv run python scripts/auth/test_connection.py` when changing SOAP behavior.

## Conventions

- English for code, docstrings, and MCP tool descriptions.
- User-facing Traditional Chinese belongs in `README.zh-TW.md` only.
- Tools return `dict` values.
- Use Pydantic `Field()` for tool parameters.

## Pull requests

1. Fork the repository and create a feature branch.
2. Keep changes focused; avoid unrelated template-style refactors.
3. Ensure tests pass locally.
4. Describe the behavior change and any new environment variables.
