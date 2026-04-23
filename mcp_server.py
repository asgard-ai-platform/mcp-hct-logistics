#!/usr/bin/env python3
import tools.hct_tools  # noqa: F401  # triggers @mcp.tool registration

from app import mcp


def main():
    mcp.run()


if __name__ == "__main__":
    main()
