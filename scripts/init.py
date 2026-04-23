#!/usr/bin/env python3
"""Legacy template initializer — this repository is already configured."""

from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    print("mcp-hct-logistics is already initialized.")
    print(f"Project root: {root}")
    print("Use: uv sync && cp .env.example .env  (then set HCT_COMPANY / HCT_PASSWORD)")


if __name__ == "__main__":
    main()
