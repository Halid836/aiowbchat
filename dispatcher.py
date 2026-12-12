from __future__ import annotations

import asyncio
from typing import Awaitable, Callable

from .client import Bot
from .router import Router
from .types.callback_query import CallbackQuery
from .types.inline_query import InlineQuery
from .types.message import Message

UpdatesSource = Callable[[], Awaitable[list[dict]]]


class Dispatcher:
    """Диспетчер обновлений (аналог aiogram.Dispatcher)."""

    def __init__(self, bot: Bot):
        self.bot = bot
        self._routers: list[Router] = []

    def include_router(self, router: Router) -> None:
        self._routers.append(router)

    async def feed_update(self, update: dict) -> None:
        # --- message ---
        raw = update.get("message")
        if raw is not None:
            msg = Message.from_dict(raw)
            msg._bot = self.bot
            for router in self._routers:
                if await router.process(msg):
                    return
            return

        # --- callback_query ---
        raw_cb = update.get("callback_query")
        if raw_cb is not None:
            cb = CallbackQuery.from_dict(raw_cb)
            cb._bot = self.bot
            for router in self._routers:
                if await router.process_callback(cb):
                    return
            return

        # --- inline_query ---
        raw_iq = update.get("inline_query")
        if raw_iq is not None:
            iq = InlineQuery.from_dict(raw_iq)
            iq._bot = self.bot
            for router in self._routers:
                if await router.process_inline(iq):
                    return
            return

        # --- stopped_message_generation ---
        stopped = update.get("stopped_message_generation")
        if stopped is not None:
            for router in self._routers:
                if await router.process_stopped(stopped):
                    return
            return

    async def start_polling(
        self,
        get_updates: UpdatesSource,
        poll_interval: float = 1.0,
    ) -> None:
        """Бесконечный цикл: get_updates() -> обработка -> пауза."""
        while True:
            updates = await get_updates()
            for upd in updates:
                await self.feed_update(upd)
            await asyncio.sleep(poll_interval) 