# MCP 新竹物流

[![PyPI version](https://img.shields.io/pypi/v/mcp-hct-logistics)](https://pypi.org/project/mcp-hct-logistics/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-hct-logistics)](https://pypi.org/project/mcp-hct-logistics/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-hct-logistics)](https://github.com/asgard-ai-platform/mcp-hct-logistics/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-hct-logistics)](https://github.com/asgard-ai-platform/mcp-hct-logistics/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-hct-logistics)](https://github.com/asgard-ai-platform/mcp-hct-logistics/commits/main)

新竹物流（HCT）的 MCP 伺服器，透過 [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) 將 `QueryEDELNO_Json` SOAP 查詢能力暴露為 AI 可呼叫工具。

[English](README.md)

## 狀態

- **測試密鑰申請中** — 此 MCP 仍在向廠家申請測試密鑰，尚未完成端到端完整測試。

## 功能特色

- **一個 MCP 工具** — 依客戶訂單編號查詢 BLN / edelno 結果
- **stdio JSON-RPC 2.0** — 標準 MCP 傳輸協定
- **`@mcp.tool()` 裝飾器** — 型別化工具註冊，回傳結構化 dict
- **SOAP 1.1 整合** — 使用 HCT 正式 WebService2 endpoint，而不是脆弱的表單 POST
- **支援 vendor test credential workflow** — 可先讀 `.env.test` 做 smoke test，本機 `.env` 可覆寫
- **即時連線檢查** — 在串 Claude / Cursor 前先驗證真實 SOAP 呼叫

## 快速開始

### 安裝

本套件尚未發布到 PyPI，以下指令皆直接由 GitHub 安裝。

**環境需求**

- Python `3.10+`
- `uv`（建議）或 `pip` 擇一
- 用於 SOAP 驗證存取的新竹物流憑證（`HCT_COMPANY`、`HCT_PASSWORD`）

#### 方式 1 — `uvx`（不安裝，按需執行）

```bash
uvx --from git+https://github.com/asgard-ai-platform/mcp-hct-logistics.git mcp-hct-logistics
```

#### 方式 2 — `pip` / `uv pip`

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-hct-logistics.git
# or
uv pip install git+https://github.com/asgard-ai-platform/mcp-hct-logistics.git
```

安裝後即可使用 `mcp-hct-logistics` 指令。

#### 方式 3 — 由原始碼安裝

```bash
git clone https://github.com/asgard-ai-platform/mcp-hct-logistics.git
cd mcp-hct-logistics
uv sync
cp .env.example .env
uv run --env-file .env mcp-hct-logistics
```

伺服器透過 stdio 走 MCP 協定，請依你使用的 client 加入設定：

### 搭配 Claude Code 使用

加入專案的 `.mcp.json`：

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

### 搭配 Claude Desktop 使用

`~/Library/Application Support/Claude/claude_desktop_config.json`（macOS）
或 `%APPDATA%\Claude\claude_desktop_config.json`（Windows）：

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

### 搭配 Cursor 使用

`~/.cursor/mcp.json`：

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

### 環境變數

| 變數 | 效果 |
|---|---|
| `HCT_COMPANY` | SOAP 驗證使用的新竹物流公司代碼。 |
| `HCT_PASSWORD` | SOAP 驗證使用的密碼。 |
| `HCT_SOAP_URL` | 選填，覆寫新竹物流 SOAP 端點。 |
| `HCT_SOAP_ACTION_QUERY_EDELNO_JSON` | 選填，覆寫 SOAPAction 標頭。 |
| `HCT_TEST_ORDER_NUMBER` | `scripts/auth/test_connection.py` 使用的測試訂單編號。 |

MCP 伺服器是由 MCP client 啟動，而不是由你的 shell 啟動；在 `~/.zshrc` 或 `~/.bashrc` 中 export 的變數**不會**傳給伺服器。請把變數放進 client 設定的 `env` 區塊，修改後重新啟動 client。

## 工具（1）

| 工具 | 說明 |
|---|---|
| `query_bln_by_order_numbers` | 以一筆或多筆 `order_numbers` 呼叫新竹物流 `QueryEDELNO_Json`。解析後的廠商 JSON 會放在 `data`，依新竹物流的回應，通常包含 `success`、`edelno`、`epino` 或 `ErrMsg` 等欄位。 |

## 工具使用範例

> **You：** 幫我查這筆 HCT 訂單目前有沒有 BLN。

**AI call：** `hct-logistics - query_bln_by_order_numbers (MCP)(order_numbers: ["DEMO-ORDER-001"])`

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

**Result：** SOAP 呼叫成功，並回傳該訂單編號的解析後 HCT 資料。

> **You：** 幫我一次查兩筆客戶訂單。

**AI call：** `hct-logistics - query_bln_by_order_numbers (MCP)(order_numbers: ["ORDER-A", "ORDER-B"])`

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

**Result：** HCT 可對不同訂單編號回不同結果，因此要逐筆檢查 `data`，不要假設整批一定同樣成功或失敗。

## 專案結構

```text
mcp-hct-logistics/
├── app.py                        # FastMCP 單例
├── mcp_server.py                 # 入口（stdio 傳輸）
├── config/settings.py            # SOAP endpoint 與 SOAPAction 預設值
├── auth/hct_credentials.py       # HCT_COMPANY / HCT_PASSWORD 載入
├── connectors/hct_soap_client.py # SOAP 1.1 request / response handling
├── tools/hct_tools.py            # query_bln_by_order_numbers
├── scripts/auth/test_connection.py
└── tests/
    ├── test_all_tools.py
    └── test_*                    # 以 SOAP 測試為主
```

## 開發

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

`scripts/auth/test_connection.py` 會做端到端 SOAP probe；`tests/test_all_tools.py` 則驗證 tool 註冊與基本呼叫行為。

## 授權

MIT License — 詳見 [LICENSE](LICENSE)。

## HCT 整合注意事項與聲明

本專案對接的是 **HCT 需認證的 EDI SOAP service**，不是公開匿名 endpoint。

> **請注意：** `QueryEDELNO_Json` 的 response schema 來自 HCT，可能帶有 tenant-specific 或 workflow-specific 欄位。README 中的範例主要用來說明回傳形狀，不保證每個帳號看到完全相同的 keys / values。

若 live SOAP check 失敗，請先檢查帳密、endpoint URL，以及公司代碼是否有權限呼叫該操作，再判斷是不是 MCP 層問題。
