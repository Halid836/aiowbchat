from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ReactionType:
    """Реакция: type + emoji или custom_emoji_id."""

    type: str  # "emoji" или "custom_emoji"
    emoji: str | None = None
    custom_emoji_id: str | None = None

    @classmethod
    def emoji_reaction(cls, emoji: str) -> "ReactionType":
        return cls(type="emoji", emoji=emoji)

    @classmethod
    def custom_emoji_reaction(cls, custom_emoji_id: str) -> "ReactionType":
        return cls(type="custom_emoji", custom_emoji_id=custom_emoji_id)

    def to_dict(self) -> dict:
        d: dict = {"type": self.type}
        if self.emoji is not None:
            d["emoji"] = self.emoji
        if self.custom_emoji_id is not None:
            d["custom_emoji_id"] = self.custom_emoji_id
        return d 