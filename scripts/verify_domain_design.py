#!/usr/bin/env python3
"""Compatibility entrypoint for TASK-1009..1016 calling verify_component_domain.py."""
from verify_component_domain import main

if __name__ == "__main__":
    raise SystemExit(main())
