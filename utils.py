from __future__ import annotations

import json
import secrets
from typing import Any


def serialize(value: Any) -> str:
    """Сложные объекты API ждёт JSON-строкой (form-urlencoded)."""
    # Если объект умеет to_dict() (наш InlineKeyboardMarkup и т.п.) — используем.
    if hasattr(value, "to_dict"):
        value = value.to_dict()
    return json.dumps(value, ensure_ascii=False)


def new_request_key() -> str:
    """32 шестнадцатеричные цифры для идемпотентных вызовов."""
    return secrets.token_hex(16) 