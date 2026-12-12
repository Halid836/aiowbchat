from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class BotCommand:
    """
    Команда бота.

    :param command: Имя без `/`.
    :param description: Что делает.
    :param is_ephemeral: В группе команда уходит боту эфемерным сообщением.
    """
    command: str
    description: str
    is_ephemeral: Optional[bool] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {
            "command": self.command,
            "description": self.description,
        }
        if self.is_ephemeral is not None:
            d["is_ephemeral"] = self.is_ephemeral
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "BotCommand":
        return cls(
            command=d["command"],
            description=d["description"],
            is_ephemeral=d.get("is_ephemeral"),
        ) 