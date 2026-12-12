from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class CallbackQuery:
    id: str
    from_user: "User"
    chat_instance: str
    data: str | None = None
    message: "Message | None" = None
    inline_message_id: str | None = None
    raw: dict = field(default_factory=dict, repr=False)
    _bot: object | None = field(default=None, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "CallbackQuery":
        from .user import User
        from .message import Message

        return cls(
            id=d["id"],
            from_user=User.from_dict(d["from"]),
            chat_instance=d["chat_instance"],
            data=d.get("data"),
            message=Message.from_dict(d["message"]) if d.get("message") else None,
            inline_message_id=d.get("inline_message_id"),
            raw=d,
        )

    def _require_bot(self):
        if self._bot is None:
            raise RuntimeError("CallbackQuery не привязан к Bot")
        return self._bot

    async def answer(
        self,
        text: str | None = None,
        *,
        show_alert: bool | None = None,
        url: str | None = None,
        cache_time: int | None = None,
    ) -> bool:
        """Ответить на это нажатие — как callback.answer() в aiogram."""
        bot = self._require_bot()
        return await bot.answer_callback_query(
            callback_query_id=self.id,
            text=text,
            show_alert=show_alert,
            url=url,
            cache_time=cache_time,
        ) 