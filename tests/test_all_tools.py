#!/usr/bin/env python3
"""MCP tool registration smoke tests."""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import tools.hct_tools  # noqa: F401, E402

from app import mcp  # noqa: E402


def test_mcp_registers_query_tool():
    tools_list = asyncio.run(mcp.list_tools())
    names = {t.name for t in tools_list}
    assert "query_bln_by_order_numbers" in names


def test_query_tool_invocation(monkeypatch):
    monkeypatch.setenv("HCT_COMPANY", "co")
    monkeypatch.setenv("HCT_PASSWORD", "pw")

    captured: dict = {}

    def fake_query(order_numbers, **kwargs):
        captured["order_numbers"] = order_numbers
        return {"success": True, "data": [], "order_numbers": order_numbers, "request_json": "[]"}

    monkeypatch.setattr("tools.hct_tools.query_edelno_json", fake_query)
    result = tools.hct_tools.query_bln_by_order_numbers(order_numbers=["A", "B"])
    assert result["success"] is True
    assert captured["order_numbers"] == ["A", "B"]
