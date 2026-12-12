from __future__ import annotations

from typing import Any, Optional

import aiohttp

from .exceptions import BotAPIError
from .methods.messages import SendMessageMixin
from .methods.chat_actions import ChatActionMixin
from .methods.forwarding import ForwardingMixin
from .methods.copying import CopyingMixin
from .methods.polls import PollsMixin
from .methods.reactions import ReactionsMixin
from .methods.editing import EditingMixin
from .methods.deleting import DeletingMixin
from .methods.locations import LocationsMixin
from .methods.dice import DiceMixin
from .methods.games import GamesMixin
from .methods.game_scores import GameScoresMixin
from .methods.checklists import ChecklistsMixin
from .methods.contacts import ContactsMixin
from .methods.photos import PhotosMixin
from .methods.documents import DocumentsMixin
from .methods.videos import VideosMixin
from .methods.animations import AnimationsMixin
from .methods.audios import AudiosMixin
from .methods.voices import VoicesMixin
from .methods.video_notes import VideoNotesMixin
from .methods.media_groups import MediaGroupsMixin
from .methods.files import FilesMixin
from .methods.callbacks import CallbacksMixin
from .methods.inline import InlineMixin
from .methods.chats import ChatsMixin
from .methods.topics import TopicsMixin
from .methods.bot_profile import BotProfileMixin
from .methods.updates import UpdatesMixin
from .methods.webapp import WebAppMixin
from .methods.guests import GuestsMixin
from .methods.stickers import StickersMixin


class Bot(
    SendMessageMixin,
    ChatActionMixin,
    ForwardingMixin,
    CopyingMixin,
    PollsMixin,
    ReactionsMixin,
    EditingMixin,
    DeletingMixin,
    LocationsMixin,
    DiceMixin,
    GamesMixin,
    GameScoresMixin,
    ChecklistsMixin,
    ContactsMixin,
    PhotosMixin,
    DocumentsMixin,
    VideosMixin,
    AnimationsMixin,
    AudiosMixin,
    VoicesMixin,
    VideoNotesMixin,
    MediaGroupsMixin,
    FilesMixin,
    CallbacksMixin,
    InlineMixin,
    ChatsMixin,
    TopicsMixin,
    BotProfileMixin,
    UpdatesMixin,
    WebAppMixin,
    GuestsMixin,
    StickersMixin,
):
    """Асинхронный клиент HTTP API ботов chat.wb.ru (аналог aiogram.Bot)."""

    BASE_URL = "https://chat.wb.ru/v3/api"

    def __init__(
        self,
        token: str,
        session: Optional[aiohttp.ClientSession] = None,
        timeout: float = 30.0,
    ) -> None:
        self.token = token
        self._session = session
        self._own_session = session is None
        self.timeout = timeout

    async def __aenter__(self) -> "Bot":
        if self._session is None:
            self._session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.close()

    async def close(self) -> None:
        if self._own_session and self._session is not None:
            await self._session.close()
            self._session = None

    async def call(self, method: str, **params: Any) -> Any:
        """Низкоуровневый вызов метода API."""
        if self._session is None:
            self._session = aiohttp.ClientSession()
        url = f"{self.BASE_URL}/bot{self.token}/{method}"
        timeout = aiohttp.ClientTimeout(total=self.timeout)
        async with self._session.post(url, data=params, timeout=timeout) as resp:
            try:
                data = await resp.json()
            except Exception:
                resp.raise_for_status()
                raise BotAPIError(resp.status, "non-JSON response")

            if not data.get("ok", False):
                err = data.get("parameters") or {}
                raise BotAPIError(
                    data.get("error_code", resp.status),
                    data.get("description", "unknown error"),
                    err.get("retry_after"),
                )
            return data.get("result") 