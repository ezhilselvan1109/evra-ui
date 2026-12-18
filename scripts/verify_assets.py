#!/usr/bin/env python3
"""Compatibility entrypoint for TASK-1004 / TASK-1023 calling verify_design_assets.py."""
from verify_design_assets import main

if __name__ == "__main__":
    raise SystemExit(main())
