from __future__ import annotations

from typing import Callable

from .types.message import Message


class Filter:
    async def __call__(self, message: Message) -> bool:
        raise NotImplementedError


class Command(Filter):
    """Команда /start, /help и т.п."""

    def __init__(self, *commands: str, prefix: str = "/"):
        self.commands = {c.lower() for c in commands}
        self.prefix = prefix

    async def __call__(self, message: Message) -> bool:
        if not message.text or not message.text.startswith(self.prefix):
            return False
        cmd = message.text[len(self.prefix):].split()[0].split("@")[0].lower()
        return cmd in self.commands


class Text(Filter):
    def __init__(self, equals: str | None = None, contains: str | None = None):
        self.equals = equals
        self.contains = contains

    async def __call__(self, message: Message) -> bool:
        if message.text is None:
            return False
        if self.equals is not None:
            return message.text == self.equals
        if self.contains is not None:
            return self.contains in message.text
        return True


class Dice(Filter):
    """Сообщение с игрой (dice)."""

    def __init__(self, emoji: str | None = None):
        self.emoji = emoji

    async def __call__(self, message: Message) -> bool:
        if message.dice is None:
            return False
        if self.emoji is not None:
            return message.dice.get("emoji") == self.emoji
        return True


class Game(Filter):
    """Сообщение с игрой бота (game)."""

    def __init__(self, short_name: str | None = None):
        self.short_name = short_name

    async def __call__(self, message: Message) -> bool:
        if message.game is None:
            return False
        if self.short_name is not None:
            return message.game.get("short_name") == self.short_name
        return True


class Checklist(Filter):
    """Сообщение со списком задач."""

    async def __call__(self, message: Message) -> bool:
        return message.checklist is not None


def F(func: Callable[[Message], bool]) -> Filter:
    """Кастомный фильтр-функция (аналог F в aiogram)."""

    class _F(Filter):
        async def __call__(self, message: Message) -> bool:
            return func(message)

    return _F() 