from __future__ import annotations

from typing import Any, Optional


class ChatAction:
    """Допустимые значения параметра action."""

    TYPING = "typing"
    UPLOAD_PHOTO = "upload_photo"
    RECORD_VIDEO = "record_video"
    UPLOAD_VIDEO = "upload_video"
    RECORD_VOICE = "record_voice"
    UPLOAD_VOICE = "upload_voice"
    UPLOAD_DOCUMENT = "upload_document"
    CHOOSE_STICKER = "choose_sticker"
    FIND_LOCATION = "find_location"
    RECORD_VIDEO_NOTE = "record_video_note"
    UPLOAD_VIDEO_NOTE = "upload_video_note"


class ChatActionMixin:
    async def send_chat_action(
        self,
        chat_id: int,
        action: str,
        *,
        message_thread_id: Optional[int] = None,
    ) -> bool:
        """
        Показывает, что бот делает: «печатает», «отправляет файл» и прочее.

        Участники чата, которые сейчас на связи, видят это несколько секунд.
        Повтор в течение секунды в том же чате ничего нового не показывает
        и отвечает true: можно повторять, пока работа идёт.

        :param chat_id: Номер чата. @username не принимается.
        :param action: Одно из значений ChatAction.
        :param message_thread_id: Номер темы форума.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"chat_id": chat_id, "action": action}
        if message_thread_id is not None:
            params["message_thread_id"] = message_thread_id
        return await self.call("sendChatAction", **params) 