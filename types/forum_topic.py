from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ForumTopic:
    """Тема форума."""

    message_thread_id: int
    name: str
    icon_color: int
    icon_custom_emoji_id: str | None = None
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "ForumTopic":
        return cls(
            message_thread_id=d["message_thread_id"],
            name=d["name"],
            icon_color=d["icon_color"],
            icon_custom_emoji_id=d.get("icon_custom_emoji_id"),
            raw=d,
        ) 