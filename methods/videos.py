from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class VideosMixin:
    async def send_video(
        self,
        chat_id: int,
        video: str,
        *,
        has_spoiler: Optional[bool] = None,
        thumbnail: Optional[str] = None,
        cover: Optional[str] = None,
        start_timestamp: Optional[int] = None,
        supports_streaming: Optional[bool] = None,
        width: Optional[int] = None,
        height: Optional[int] = None,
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
        Отправляет видео.

        :param chat_id: Номер чата. @username не принимается.
        :param video: Файл: часть запроса, attach://<часть>, file_id
            или адрес http(s), который шлюз скачает сам.
        :param has_spoiler: Скрыть под спойлером.
        :param thumbnail: Принимается и не используется: превью сервис
            делает из самого файла.
        :param cover: Принимается и не используется: обложку сервис
            берёт из самого видео.
        :param start_timestamp: Принимается и не используется:
            видео начинается с начала.
        :param supports_streaming: Принимается и ничего не меняет:
            любое видео сервиса воспроизводится по ходу загрузки.
        :param width: Ширина, пиксели.
        :param height: Высота, пиксели.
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
        :return: Объект Message (с video).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "video": video,
        }

        scalar = {
            "has_spoiler": has_spoiler,
            "thumbnail": thumbnail,
            "cover": cover,
            "start_timestamp": start_timestamp,
            "supports_streaming": supports_streaming,
            "width": width,
            "height": height,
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

        return await self.call("sendVideo", **params) 