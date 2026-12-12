from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class MediaGroupsMixin:
    async def send_media_group(
        self,
        chat_id: int,
        media: list[dict],
        *,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> list[dict]:
        """
        Отправляет альбом.

        Альбом уходит одним действием: вложения встают в чат подряд,
        все или ни одного. Кнопок у альбома нет.

        :param chat_id: Номер чата. @username не принимается.
        :param media: От 2 до 10 файлов (InputMedia) по умолчанию.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Список Message (по одному на каждое вложение).
        """
        if not media or len(media) < 2 or len(media) > 10:
            raise ValueError("media: от 2 до 10 файлов")

        params: dict[str, Any] = {
            "chat_id": chat_id,
            "media": serialize(media),
        }

        scalar = {
            "message_thread_id": message_thread_id,
            "reply_to_message_id": reply_to_message_id,
            "protect_content": protect_content,
            "disable_notification": disable_notification,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if reply_parameters is not None:
            params["reply_parameters"] = serialize(reply_parameters)

        return await self.call("sendMediaGroup", **params) 