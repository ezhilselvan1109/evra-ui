#!/usr/bin/env python3
"""Compatibility entrypoint for TASK-1006 invoking 8-Pilot spec validation."""
from verify_component_design_specs import main

if __name__ == "__main__":
    raise SystemExit(main("pilot"))
