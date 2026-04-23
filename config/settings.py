"""HCT logistics EDI configuration."""

import os

# Published HCT EDI WebService2 endpoint (production).
HCT_SOAP_URL = os.environ.get(
    "HCT_SOAP_URL",
    "https://Hctrt.hct.com.tw/EDI_WebService2/Service1.asmx",
).rstrip("/")

HCT_SOAP_ACTION_QUERY_EDELNO_JSON = os.environ.get(
    "HCT_SOAP_ACTION_QUERY_EDELNO_JSON",
    "http://tempuri.org/QueryEDELNO_Json",
)
