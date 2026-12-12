from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class ForwardingMixin:
    async def forward_message(
        self,
        chat_id: int,
        from_chat_id: int,
        message_id: int,
        *,
        message_thread_id: Optional[int] = None,
        disable_notification: Optional[bool] = None,
        protect_content: Optional[bool] = None,
        caption: Optional[str] = None,
        caption_entities: Optional[list[dict]] = None,
        parse_mode: Optional[str] = None,
        show_caption_above_media: Optional[bool] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        message_effect_id: Optional[str] = None,
        reply_markup: Optional[dict] = None,
    ) -> dict:
        """
        Пересылает сообщение, которое бот может прочитать.

        Ответ — сообщение с forward_origin. Если пересылка сделана,
        а сервис сообщения боту не показывает, ответ — 502.

        :param chat_id: Куда переслать.
        :param from_chat_id: Откуда берут сообщение.
        :param message_id: Номер сообщения.
        :param message_thread_id: Номер темы форума.
        :param disable_notification: Без звука.
        :param protect_content: true даёт 400.
        :param caption: У копии нет: 400 (кроме пустой у copyMessage).
        :param caption_entities: 400.
        :param parse_mode: 400.
        :param show_caption_above_media: 400.
        :param reply_parameters: 400.
        :param reply_to_message_id: 400.
        :param message_effect_id: 400.
        :param reply_markup: 400.
        :return: Объект Message (с forward_origin).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "from_chat_id": from_chat_id,
            "message_id": message_id,
        }

        scalar = {
            "message_thread_id": message_thread_id,
            "disable_notification": disable_notification,
            "protect_content": protect_content,
            "caption": caption,
            "parse_mode": parse_mode,
            "show_caption_above_media": show_caption_above_media,
            "reply_to_message_id": reply_to_message_id,
            "message_effect_id": message_effect_id,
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

        return await self.call("forwardMessage", **params)

    async def forward_messages(
        self,
        chat_id: int,
        from_chat_id: int,
        message_ids: list[int],
        *,
        message_thread_id: Optional[int] = None,
        disable_notification: Optional[bool] = None,
        protect_content: Optional[bool] = None,
        caption: Optional[str] = None,
        caption_entities: Optional[list[dict]] = None,
        parse_mode: Optional[str] = None,
        show_caption_above_media: Optional[bool] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        message_effect_id: Optional[str] = None,
        reply_markup: Optional[dict] = None,
    ) -> list[dict]:
        """
        Пересылает до 100 сообщений.

        Номера в ответе — настоящие номера сделанных копий; сообщение,
        которого нет или которое бот не читает, номера не получает.
        Сообщение, названное дважды, пересылается один раз.

        :param chat_id: Куда переслать.
        :param from_chat_id: Откуда берут сообщения.
        :param message_ids: От 1 до 100 номеров.
        :return: Список MessageId — настоящие номера сделанных копий.
        """
        if not message_ids or len(message_ids) > 100:
            raise ValueError("message_ids: от 1 до 100 номеров")

        params: dict[str, Any] = {
            "chat_id": chat_id,
            "from_chat_id": from_chat_id,
            "message_ids": serialize(message_ids),
        }

        scalar = {
            "message_thread_id": message_thread_id,
            "disable_notification": disable_notification,
            "protect_content": protect_content,
            "caption": caption,
            "parse_mode": parse_mode,
            "show_caption_above_media": show_caption_above_media,
            "reply_to_message_id": reply_to_message_id,
            "message_effect_id": message_effect_id,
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

        return await self.call("forwardMessages", **params) 