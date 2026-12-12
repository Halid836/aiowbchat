from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class User:
    """Человек или бот."""

    id: int
    is_bot: bool
    first_name: str
    last_name: str | None = None
    username: str | None = None
    is_premium: bool | None = None
    added_to_attachment_menu: bool | None = None
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "User":
        return cls(
            id=d["id"],
            is_bot=d["is_bot"],
            first_name=d["first_name"],
            last_name=d.get("last_name"),
            username=d.get("username"),
            is_premium=d.get("is_premium"),
            added_to_attachment_menu=d.get("added_to_attachment_menu"),
            raw=d,
        ) 