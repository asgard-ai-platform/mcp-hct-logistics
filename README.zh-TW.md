# mcp-hct-logistics

[Model Context Protocol (MCP)](https://modelcontextprotocol.io/) 伺服器，用於 **新竹物流（HCT）** EDI：透過官方 **EDI WebService2** 的 **SOAP 1.1** 呼叫 `QueryEDELNO_Json`，依客戶訂單編號查詢相關託運／BLN 資訊。屬於 [Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態。

[English](README.md)

## 特色

- **stdio JSON-RPC** — 標準 MCP 傳輸
- **SOAP 1.1** — 對 `Service1.asmx` 使用 `SOAPAction`（較不建議直接對 `.asmx/作業名稱` 做 form POST，實務上較易失敗）
- **主要工具** — `query_bln_by_order_numbers`：一個或多個訂單編號 → 解析後的 HCT JSON
- **測試** — `pytest` 單元測試（Mock HTTP）＋ `scripts/auth/test_connection.py` 真實連線驗證

## 需求

- Python 3.10+
- 建議使用 [uv](https://docs.astral.sh/uv/)
- HCT EDI 的 **公司代碼** 與 **密碼**（請參考廠商 API／EDI 文件）

## 快速開始

```bash
uv sync
cp .env.example .env
# 編輯 .env，設定 HCT_COMPANY、HCT_PASSWORD

# 真實 SOAP 連線測試（若尚未建立 .env，會先讀取 .env.test 的廠商測試帳號）
uv run python scripts/auth/test_connection.py

# 啟動 MCP 伺服器
uv run --env-file .env python mcp_server.py
```

## 環境變數

| 變數 | 說明 |
|------|------|
| `HCT_COMPANY` | EDI 公司／帳號代碼 |
| `HCT_PASSWORD` | EDI 密碼 |
| `HCT_SOAP_URL` | 選用。預設：`https://Hctrt.hct.com.tw/EDI_WebService2/Service1.asmx` |
| `HCT_SOAP_ACTION_QUERY_EDELNO_JSON` | 選用。預設：`http://tempuri.org/QueryEDELNO_Json` |
| `HCT_TEST_ORDER_NUMBER` | 選用。僅供 `scripts/auth/test_connection.py` 測試的訂單編號 |

`.env.test` 內含廠商文件公開之**測試**帳密，方便本機冒煙測試；若同時存在 `.env`，載入順序為先 `.env.test` 再 `.env`（後者覆寫前者）。

## MCP 工具

### `query_bln_by_order_numbers`

- **參數**：`order_numbers`（字串陣列）
- **回傳**：`dict`，含 `success`、`data`（HCT 回傳之 JSON）、`order_numbers`、`request_json`

實際欄位依 HCT 定義（例如 `success`、`edelno`、`epino`、`ErrMsg`）。

## 專案結構

```
mcp-hct-logistics/
├── app.py
├── mcp_server.py
├── config/
│   ├── settings.py
│   └── env_loader.py
├── auth/
│   └── hct_credentials.py
├── connectors/
│   └── hct_soap_client.py
├── tools/
│   └── hct_tools.py
├── scripts/auth/test_connection.py
└── tests/
```

## 開發

```bash
uv sync --extra dev
uv run pytest tests/ -q
```

## Claude／Cursor

請參考 `.mcp.json` 的 `mcpServers` 範例（使用 `uv run mcp-hct-logistics`）。

## 授權

MIT — 見 [LICENSE](LICENSE)。
