from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class ChatPermissions:
    """
    Что участникам чата можно.

    :param can_send_messages: Писать сообщения.
    :param can_send_audios: Отправлять музыку.
    :param can_send_documents: Отправлять документы.
    :param can_send_photos: Отправлять фото.
    :param can_send_videos: Отправлять видео.
    :param can_send_video_notes: Отправлять круглые видео.
    :param can_send_voice_notes: Отправлять голосовые.
    :param can_send_polls: Повторяет can_send_messages.
    :param can_send_other_messages: Повторяет право отправлять файлы.
    :param can_add_web_page_previews: Повторяет can_send_messages.
    :param can_change_info: Менять описание чата.
    :param can_invite_users: Приглашать людей.
    :param can_pin_messages: Закреплять сообщения.
    :param can_manage_topics: Управлять темами форума.
    """
    can_send_messages: Optional[bool] = None
    can_send_audios: Optional[bool] = None
    can_send_documents: Optional[bool] = None
    can_send_photos: Optional[bool] = None
    can_send_videos: Optional[bool] = None
    can_send_video_notes: Optional[bool] = None
    can_send_voice_notes: Optional[bool] = None
    can_send_polls: Optional[bool] = None
    can_send_other_messages: Optional[bool] = None
    can_add_web_page_previews: Optional[bool] = None
    can_change_info: Optional[bool] = None
    can_invite_users: Optional[bool] = None
    can_pin_messages: Optional[bool] = None
    can_manage_topics: Optional[bool] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {}
        for k in (
            "can_send_messages",
            "can_send_audios",
            "can_send_documents",
            "can_send_photos",
            "can_send_videos",
            "can_send_video_notes",
            "can_send_voice_notes",
            "can_send_polls",
            "can_send_other_messages",
            "can_add_web_page_previews",
            "can_change_info",
            "can_invite_users",
            "can_pin_messages",
            "can_manage_topics",
        ):
            v = getattr(self, k)
            if v is not None:
                d[k] = v
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "ChatPermissions":
        return cls(
            can_send_messages=d.get("can_send_messages"),
            can_send_audios=d.get("can_send_audios"),
            can_send_documents=d.get("can_send_documents"),
            can_send_photos=d.get("can_send_photos"),
            can_send_videos=d.get("can_send_videos"),
            can_send_video_notes=d.get("can_send_video_notes"),
            can_send_voice_notes=d.get("can_send_voice_notes"),
            can_send_polls=d.get("can_send_polls"),
            can_send_other_messages=d.get("can_send_other_messages"),
            can_add_web_page_previews=d.get("can_add_web_page_previews"),
            can_change_info=d.get("can_change_info"),
            can_invite_users=d.get("can_invite_users"),
            can_pin_messages=d.get("can_pin_messages"),
            can_manage_topics=d.get("can_manage_topics"),
        ) 