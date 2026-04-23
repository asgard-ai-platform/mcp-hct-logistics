"""HCT EDI web service credentials from environment variables."""

import os


def get_company() -> str:
    """HCT company code (EDI account)."""
    return (os.environ.get("HCT_COMPANY") or "").strip()


def get_password() -> str:
    """HCT EDI password."""
    return (os.environ.get("HCT_PASSWORD") or "").strip()


def require_credentials() -> tuple[str, str]:
    """Return (company, password) or raise ValueError if missing."""
    company = get_company()
    password = get_password()
    if not company or not password:
        raise ValueError(
            "HCT_COMPANY and HCT_PASSWORD must be set (see .env.example). "
            "For vendor-published test credentials, copy .env.test to .env."
        )
    return company, password
