#!/usr/bin/env python3
"""Compatibility entrypoint for TASK-1003 invoking foundation spec validation."""
from verify_component_design_specs import main

if __name__ == "__main__":
    raise SystemExit(main("foundation"))
