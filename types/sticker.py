from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Sticker:
    """
    Стикер.
    """
    file_id: str
    file_unique_id: str
    file_size: int
    type: str
    width: int
    height: int
    emoji: str
    is_animated: bool
    is_video: bool
    set_name: str | None = None
    custom_emoji_id: str | None = None
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "Sticker":
        return cls(
            file_id=d["file_id"],
            file_unique_id=d["file_unique_id"],
            file_size=d["file_size"],
            type=d["type"],
            width=d["width"],
            height=d["height"],
            emoji=d["emoji"],
            is_animated=d["is_animated"],
            is_video=d["is_video"],
            set_name=d.get("set_name"),
            custom_emoji_id=d.get("custom_emoji_id"),
            raw=d,
        ) 