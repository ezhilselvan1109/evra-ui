#!/usr/bin/env python3
"""Compatibility entrypoint for TASK-1017 calling verify_component_inventory.py."""
from verify_component_inventory import main

if __name__ == "__main__":
    raise SystemExit(main())
