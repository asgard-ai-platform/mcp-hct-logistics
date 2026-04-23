"""Unit tests for HCT SOAP helpers (no live network)."""

from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import pytest

from connectors import hct_soap_client as soap


def test_order_numbers_to_request_json():
    assert soap.order_numbers_to_request_json([" a ", "b"]) == '["a", "b"]'


def test_order_numbers_to_request_json_rejects_empty():
    with pytest.raises(ValueError):
        soap.order_numbers_to_request_json([])
    with pytest.raises(ValueError):
        soap.order_numbers_to_request_json(["", "  "])


def test_build_query_edelno_json_body_escapes():
    xml = soap.build_query_edelno_json_body('c&o', 'p<w', '["x"]')
    assert "<company>c&amp;o</company>" in xml
    assert "<password>p&lt;w</password>" in xml
    assert "<json>[&quot;x&quot;]</json>" in xml  # json.dumps uses double quotes


def test_parse_query_edelno_json_response():
    xml = """<?xml version="1.0"?>
    <soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
      <soap:Body>
        <QueryEDELNO_JsonResponse xmlns="http://tempuri.org/">
          <QueryEDELNO_JsonResult>[{"success": "Y", "edelno": "1"}]</QueryEDELNO_JsonResult>
        </QueryEDELNO_JsonResponse>
      </soap:Body>
    </soap:Envelope>"""
    data = soap.parse_query_edelno_json_response(xml)
    assert data == [{"success": "Y", "edelno": "1"}]


def test_query_edelno_json_success(monkeypatch):
    monkeypatch.setenv("HCT_COMPANY", "co")
    monkeypatch.setenv("HCT_PASSWORD", "pw")

    fake_xml = """<?xml version="1.0"?>
    <Envelope xmlns="http://schemas.xmlsoap.org/soap/envelope/">
      <Body>
        <QueryEDELNO_JsonResponse xmlns="http://tempuri.org/">
          <QueryEDELNO_JsonResult>[{"success": "N"}]</QueryEDELNO_JsonResult>
        </QueryEDELNO_JsonResponse>
      </Body>
    </Envelope>"""

    mock_resp = MagicMock()
    mock_resp.text = fake_xml
    mock_resp.raise_for_status = MagicMock()

    mock_session = MagicMock()
    mock_session.post = MagicMock(return_value=mock_resp)

    out = soap.query_edelno_json(["ORD1"], session=mock_session, timeout=5.0)
    assert out["success"] is True
    assert out["data"] == [{"success": "N"}]
    assert out["order_numbers"] == ["ORD1"]
    mock_session.post.assert_called_once()
    call_kw = mock_session.post.call_args.kwargs
    assert "SOAPAction" in call_kw["headers"]
