#!/usr/bin/env python3
"""Verify HCT EDI SOAP connectivity using QueryEDELNO_Json.

Loads `.env.test` (vendor-published test credentials) then `.env` if present.

Usage:
    uv run python scripts/auth/test_connection.py
    uv run --env-file .env python scripts/auth/test_connection.py
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from config.env_loader import load_standard_env  # noqa: E402
from connectors.hct_soap_client import query_edelno_json  # noqa: E402


def main() -> None:
    load_standard_env(ROOT)

    print("=" * 60)
    print("HCT logistics — SOAP connection test (QueryEDELNO_Json)")
    print("=" * 60)

    company = os.environ.get("HCT_COMPANY", "")
    if not company:
        print("ERROR: HCT_COMPANY is not set.")
        print("  Copy .env.example to .env, or rely on .env.test for vendor test credentials.")
        sys.exit(1)
    print(f"HCT_COMPANY: {company!r} (password hidden)")

    order = os.environ.get("HCT_TEST_ORDER_NUMBER", "DEMO-ORDER-001")
    print(f"Test order number: {order!r}")

    result = query_edelno_json([order], timeout=45.0)
    print("\nParsed JSON from HCT (data field):")
    print(json.dumps(result.get("data"), ensure_ascii=False, indent=2))
    print("\nFull tool-shaped result (without re-printing large blobs):")
    summary = {k: result[k] for k in ("success", "order_numbers", "request_json")}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("\nOK — SOAP call completed and JSON was parsed.")


if __name__ == "__main__":
    main()
