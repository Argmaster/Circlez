from __future__ import annotations

import json
from pathlib import Path

CIRCLEZ_CONFIG_FILE_PATH = Path.cwd() / "circlez.json"
CIRCLEZ_CONFIG = (
    json.loads(CIRCLEZ_CONFIG_FILE_PATH.read_text(encoding="utf-8"))
    if CIRCLEZ_CONFIG_FILE_PATH.exists()
    else {}
)
