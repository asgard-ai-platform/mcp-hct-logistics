"""MCP tools for HCT (Hsinchu Logistics) EDI web services."""

from __future__ import annotations

from typing import Any

from pydantic import Field

from app import mcp
from connectors.hct_soap_client import query_edelno_json


@mcp.tool()
def query_bln_by_order_numbers(
    order_numbers: list[str] = Field(
        description="One or more customer order numbers to look up in HCT EDI (maps to BLN / edelno fields in the response).",
    ),
) -> dict[str, Any]:
    """Query HCT `QueryEDELNO_Json` over SOAP 1.1 and return parsed JSON from the vendor.

    The response is returned under `data` and follows HCT's schema (for example
    success, edelno, epino, ErrMsg). Network and credential errors are raised as
    exceptions with context.
    """
    return query_edelno_json(order_numbers)
