#!/usr/bin/env python3
"""Compatibility entrypoint for TASK-1018/1019 calling verify_platform_design.py."""
from verify_platform_design import main

if __name__ == "__main__":
    raise SystemExit(main())
