from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class VoicesMixin:
    async def send_voice(
        self,
        chat_id: int,
        voice: str,
        *,
        duration: Optional[int] = None,
        caption: Optional[str] = None,
        parse_mode: Optional[str] = None,
        caption_entities: Optional[list[dict]] = None,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет голосовое сообщение.

        :param chat_id: Номер чата. @username не принимается.
        :param voice: Файл: часть запроса, attach://<часть>, file_id
            или адрес http(s), который шлюз скачает сам.
        :param duration: Длительность, секунды.
        :param caption: Подпись к файлу, до 4096 единиц UTF-16.
        :param parse_mode: MarkdownV2, Markdown или HTML.
        :param caption_entities: Выделения в подписи (если нет parse_mode).
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с voice).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "voice": voice,
        }

        scalar = {
            "duration": duration,
            "caption": caption,
            "parse_mode": parse_mode,
            "message_thread_id": message_thread_id,
            "reply_to_message_id": reply_to_message_id,
            "protect_content": protect_content,
            "disable_notification": disable_notification,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        complex_ = {
            "caption_entities": caption_entities,
            "reply_parameters": reply_parameters,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("sendVoice", **params) 