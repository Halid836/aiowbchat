from __future__ import annotations

from typing import Awaitable, Callable

from .filters import Filter
from .types.callback_query import CallbackQuery
from .types.inline_query import InlineQuery
from .types.message import Message

Handler = Callable[[Message], Awaitable[None]]
CallbackHandler = Callable[[CallbackQuery], Awaitable[None]]
InlineHandler = Callable[[InlineQuery], Awaitable[None]]
StoppedHandler = Callable[[dict], Awaitable[None]]


class CallbackFilter:
    async def __call__(self, callback: CallbackQuery) -> bool:
        raise NotImplementedError


class CallbackData(CallbackFilter):
    def __init__(self, equals: str | None = None, startswith: str | None = None):
        self.equals = equals
        self.startswith = startswith

    async def __call__(self, callback: CallbackQuery) -> bool:
        if callback.data is None:
            return False
        if self.equals is not None:
            return callback.data == self.equals
        if self.startswith is not None:
            return callback.data.startswith(self.startswith)
        return True


class InlineFilter:
    async def __call__(self, inline_query: InlineQuery) -> bool:
        raise NotImplementedError


class Router:
    """Роутер как в aiogram 3: регистрирует обработчики по фильтрам."""

    def __init__(self, name: str | None = None):
        self.name = name
        self._message_handlers: list[tuple[list[Filter], Handler]] = []
        self._callback_handlers: list[tuple[list[CallbackFilter], CallbackHandler]] = []
        self._inline_handlers: list[tuple[list[InlineFilter], InlineHandler]] = []
        self._stopped_handlers: list[StoppedHandler] = []

    def message(self, *filters: Filter):
        def decorator(func: Handler) -> Handler:
            self._message_handlers.append((list(filters), func))
            return func

        return decorator

    def callback_query(self, *filters: CallbackFilter):
        def decorator(func: CallbackHandler) -> CallbackHandler:
            self._callback_handlers.append((list(filters), func))
            return func

        return decorator

    def inline_query(self, *filters: InlineFilter):
        def decorator(func: InlineHandler) -> InlineHandler:
            self._inline_handlers.append((list(filters), func))
            return func

        return decorator

    def stopped_generation(self):
        def decorator(func: StoppedHandler) -> StoppedHandler:
            self._stopped_handlers.append(func)
            return func

        return decorator

    async def process(self, message: Message) -> bool:
        for filters, handler in self._message_handlers:
            if all([await f(message) for f in filters]):
                await handler(message)
                return True
        return False

    async def process_callback(self, callback: CallbackQuery) -> bool:
        for filters, handler in self._callback_handlers:
            if all([await f(callback) for f in filters]):
                await handler(callback)
                return True
        return False

    async def process_inline(self, inline_query: InlineQuery) -> bool:
        for filters, handler in self._inline_handlers:
            if all([await f(inline_query) for f in filters]):
                await handler(inline_query)
                return True
        return False

    async def process_stopped(self, data: dict) -> bool:
        for handler in self._stopped_handlers:
            await handler(data)
            return True
        return False 