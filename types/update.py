from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Update:
    """
    Обновление: его номер и ровно одно из полей-видов.
    """
    update_id: int
    kind: str | None = None             # напр. "message", "callback_query", ...
    value: Any = None                   # уже распарсенный объект (Message, CallbackQuery, ...)
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "Update":
        """
        Автоматически определяет вид обновления и оборачивает объект
        в соответствующий тип из aiowbchat.types.
        """
        # Ленивые импорты, чтобы не плодить циклы
        from .message import Message
        from .callback_query import CallbackQuery
        from .inline_query import InlineQuery

        kind = None
        value = None

        for k in (
            "message",
            "edited_message",
            "channel_post",
            "edited_channel_post",
            "callback_query",
            "my_chat_member",
            "message_reaction",
            "inline_query",
            "chosen_inline_result",
            "chat_member",
            "chat_join_request",
            "poll",
            "poll_answer",
            "stopped_message_generation",
            "guest_message",
        ):
            if k in d:
                kind = k
                raw_value = d[k]
                if k in ("message", "edited_message", "channel_post",
                         "edited_channel_post", "guest_message"):
                    value = Message.from_dict(raw_value)
                elif k == "callback_query":
                    value = CallbackQuery.from_dict(raw_value)
                elif k == "inline_query":
                    value = InlineQuery.from_dict(raw_value)
                else:
                    value = raw_value  # остальные пока как raw dict
                break

        return cls(
            update_id=d["update_id"],
            kind=kind,
            value=value,
            raw=d,
        ) 