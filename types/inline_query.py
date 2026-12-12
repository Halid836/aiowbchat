from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class InlineQuery:
    id: str
    from_user: "User"
    query: str
    offset: str
    chat_type: str | None = None
    raw: dict = field(default_factory=dict, repr=False)
    _bot: object | None = field(default=None, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "InlineQuery":
        from .user import User

        return cls(
            id=d["id"],
            from_user=User.from_dict(d["from"]),
            query=d["query"],
            offset=d["offset"],
            chat_type=d.get("chat_type"),
            raw=d,
        )

    def _require_bot(self):
        if self._bot is None:
            raise RuntimeError("InlineQuery не привязан к Bot")
        return self._bot

    async def answer(
        self,
        results: list,
        *,
        next_offset: str | None = None,
        cache_time: int | None = None,
        is_personal: bool | None = None,
        button=None,
        switch_pm_text: str | None = None,
        switch_pm_parameter: str | None = None,
    ) -> bool:
        """Ответить на этот inline-запрос — как inline_query.answer()."""
        bot = self._require_bot()
        return await bot.answer_inline_query(
            inline_query_id=self.id,
            results=results,
            next_offset=next_offset,
            cache_time=cache_time,
            is_personal=is_personal,
            button=button,
            switch_pm_text=switch_pm_text,
            switch_pm_parameter=switch_pm_parameter,
        ) 