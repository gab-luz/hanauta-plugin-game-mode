#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent
SERVICE_KEY = "game_mode"


def register_hanauta_plugin() -> dict[str, object]:
    """Metadata-only entrypoint for Hanauta Game Mode integration."""
    return {
        "id": SERVICE_KEY,
        "name": "Game Mode",
        "service_sections": [],
    }
