from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class VideoNotesMixin:
    async def send_video_note(
        self,
        chat_id: int,
        video_note: str,
        *,
        length: Optional[int] = None,
        thumbnail: Optional[str] = None,
        duration: Optional[int] = None,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет круглое видео.

        :param chat_id: Номер чата. @username не принимается.
        :param video_note: Файл: часть запроса, attach://<часть>, file_id
            или адрес http(s), который шлюз скачает сам.
        :param length: Диаметр, пиксели; по умолчанию 240.
        :param thumbnail: Принимается и не используется: превью сервис
            делает из самого файла.
        :param duration: Длительность, секунды.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с video_note).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "video_note": video_note,
        }

        scalar = {
            "length": length,
            "thumbnail": thumbnail,
            "duration": duration,
            "message_thread_id": message_thread_id,
            "reply_to_message_id": reply_to_message_id,
            "protect_content": protect_content,
            "disable_notification": disable_notification,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        complex_ = {
            "reply_parameters": reply_parameters,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("sendVideoNote", **params) 