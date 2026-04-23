"""SOAP 1.1 client for HCT EDI WebService2 (Service1.asmx)."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from typing import Any

import requests

from config.settings import HCT_SOAP_ACTION_QUERY_EDELNO_JSON, HCT_SOAP_URL
from auth.hct_credentials import require_credentials

SOAP_ENVELOPE_NS = "http://schemas.xmlsoap.org/soap/envelope/"
TEMPURI_NS = "http://tempuri.org/"


def _escape_xml_text(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_query_edelno_json_body(company: str, password: str, json_payload: str) -> str:
    """Build SOAP 1.1 XML body for QueryEDELNO_Json."""
    return f"""<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <QueryEDELNO_Json xmlns="http://tempuri.org/">
      <company>{_escape_xml_text(company)}</company>
      <password>{_escape_xml_text(password)}</password>
      <json>{_escape_xml_text(json_payload)}</json>
    </QueryEDELNO_Json>
  </soap:Body>
</soap:Envelope>"""


def order_numbers_to_request_json(order_numbers: list[str]) -> str:
    """Serialize order numbers for the HCT `json` parameter.

    The vendor WSDL types this field as a string; live verification accepts a JSON
    array of order number strings.
    """
    cleaned = [str(x).strip() for x in order_numbers if str(x).strip()]
    if not cleaned:
        raise ValueError("order_numbers must contain at least one non-empty value")
    return json.dumps(cleaned, ensure_ascii=False)


def parse_query_edelno_json_response(xml_text: str) -> Any:
    """Parse SOAP response XML and return the inner JSON from QueryEDELNO_JsonResult."""
    root = ET.fromstring(xml_text)
    # Local name only — avoid strict namespace prefixes from the server
    result_el = None
    for el in root.iter():
        if el.tag.split("}")[-1] == "QueryEDELNO_JsonResult":
            result_el = el
            break
    if result_el is None or not (result_el.text and result_el.text.strip()):
        raise ValueError("SOAP response missing QueryEDELNO_JsonResult text")
    raw = result_el.text.strip()
    return json.loads(raw)


def query_edelno_json(
    order_numbers: list[str],
    *,
    timeout: float = 30.0,
    session: requests.Session | None = None,
) -> dict[str, Any]:
    """Call QueryEDELNO_Json via SOAP and return a structured dict.

    Returns:
        dict with keys: success (bool), data (parsed JSON from HCT), raw_xml (str),
        order_numbers (list[str]).
    """
    company, password = require_credentials()
    payload_json = order_numbers_to_request_json(order_numbers)
    body = build_query_edelno_json_body(company, password, payload_json)
    sess = session or requests.Session()
    response = sess.post(
        HCT_SOAP_URL,
        data=body.encode("utf-8"),
        headers={
            "Content-Type": 'text/xml; charset=utf-8',
            "SOAPAction": HCT_SOAP_ACTION_QUERY_EDELNO_JSON,
        },
        timeout=timeout,
    )
    response.raise_for_status()
    xml_text = response.text
    try:
        data = parse_query_edelno_json_response(xml_text)
    except (ET.ParseError, ValueError, json.JSONDecodeError) as e:
        snippet = re.sub(r"\s+", " ", xml_text)[:500]
        raise ValueError(f"Failed to parse SOAP/JSON response: {e}. Snippet: {snippet}") from e
    return {
        "success": True,
        "data": data,
        "order_numbers": [str(x).strip() for x in order_numbers if str(x).strip()],
        "request_json": payload_json,
    }
