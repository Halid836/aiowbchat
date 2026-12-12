from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class MenuButton:
    """
    Кнопка меню бота.

    type: commands | web_app | default
    """
    type: str
    text: Optional[str] = None
    web_app: Optional[Any] = None  # WebAppInfo

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"type": self.type}
        if self.text is not None:
            d["text"] = self.text
        if self.web_app is not None:
            d["web_app"] = (
                self.web_app.to_dict()
                if hasattr(self.web_app, "to_dict")
                else self.web_app
            )
        return d 