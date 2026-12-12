from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class BotCommandScope:
    """
    Для кого команды.

    type: default | all_private_chats | all_group_chats |
          all_chat_administrators | chat | chat_administrators | chat_member
    """
    type: str
    chat_id: Optional[int | str] = None
    user_id: Optional[int] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"type": self.type}
        if self.chat_id is not None:
            d["chat_id"] = self.chat_id
        if self.user_id is not None:
            d["user_id"] = self.user_id
        return d 