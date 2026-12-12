from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class EditingMixin:
    async def edit_message_text(
        self,
        text: str,
        *,
        chat_id: Optional[int] = None,
        message_id: Optional[int] = None,
        inline_message_id: Optional[str] = None,
        parse_mode: Optional[str] = None,
        entities: Optional[list[dict]] = None,
        link_preview_options: Optional[dict] = None,
        disable_web_page_preview: Optional[bool] = None,
        reply_markup: Optional[Any] = None,
    ) -> Any:
        """
        Правит текст сообщения, которое бот отправил.

        Нужна одна из пар: (chat_id, message_id) или inline_message_id.

        :param text: Новый текст.
        :param chat_id: Номер чата; нужен вместе с message_id.
        :param message_id: Номер сообщения.
        :param inline_message_id: Сообщение, отправленное inline;
            вместо chat_id и message_id.
        :param parse_mode: MarkdownV2, Markdown или HTML.
        :param entities: Выделения (если нет parse_mode).
        :param link_preview_options: Предпросмотр ссылки (LinkPreviewOptions).
        :param disable_web_page_preview: Короткая запись link_preview_options.is_disabled.
        :param reply_markup: Новые кнопки (InlineKeyboardMarkup);
            без них прежние остаются.
        :return: Объект Message (при правке обычного сообщения)
            или True (при правке inline-сообщения).
        """
        params: dict[str, Any] = {"text": text}

        scalar = {
            "chat_id": chat_id,
            "message_id": message_id,
            "inline_message_id": inline_message_id,
            "parse_mode": parse_mode,
            "disable_web_page_preview": disable_web_page_preview,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        complex_ = {
            "entities": entities,
            "link_preview_options": link_preview_options,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("editMessageText", **params)

    async def edit_message_caption(
        self,
        *,
        caption: Optional[str] = None,
        chat_id: Optional[int] = None,
        message_id: Optional[int] = None,
        inline_message_id: Optional[str] = None,
        parse_mode: Optional[str] = None,
        caption_entities: Optional[list[dict]] = None,
        reply_markup: Optional[Any] = None,
    ) -> Any:
        """
        Меняет подпись к файлу.

        Нужна одна из пар: (chat_id, message_id) или inline_message_id.

        :param caption: Подпись к файлу, до 4096 единиц UTF-16.
        :param chat_id: Номер чата; нужен вместе с message_id.
        :param message_id: Номер сообщения.
        :param inline_message_id: Сообщение, отправленное inline;
            вместо chat_id и message_id.
        :param parse_mode: MarkdownV2, Markdown или HTML.
        :param caption_entities: Выделения в подписи (если нет parse_mode).
        :param reply_markup: Новые кнопки (InlineKeyboardMarkup);
            без них прежние остаются.
        :return: Объект Message (при правке обычного сообщения)
            или True (при правке inline-сообщения).
        """
        params: dict[str, Any] = {}

        scalar = {
            "caption": caption,
            "chat_id": chat_id,
            "message_id": message_id,
            "inline_message_id": inline_message_id,
            "parse_mode": parse_mode,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        complex_ = {
            "caption_entities": caption_entities,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("editMessageCaption", **params)

    async def edit_message_media(
        self,
        media: dict,
        *,
        chat_id: Optional[int] = None,
        message_id: Optional[int] = None,
        inline_message_id: Optional[str] = None,
        reply_markup: Optional[Any] = None,
    ) -> Any:
        """
        Заменяет файл в сообщении.

        Нужна одна из пар: (chat_id, message_id) или inline_message_id.

        :param media: Новый файл и подпись (InputMedia).
        :param chat_id: Номер чата; нужен вместе с message_id.
        :param message_id: Номер сообщения.
        :param inline_message_id: Сообщение, отправленное inline;
            вместо chat_id и message_id.
        :param reply_markup: Новые кнопки (InlineKeyboardMarkup);
            без них прежние остаются.
        :return: Объект Message (при правке обычного сообщения)
            или True (при правке inline-сообщения).
        """
        params: dict[str, Any] = {"media": serialize(media)}

        scalar = {
            "chat_id": chat_id,
            "message_id": message_id,
            "inline_message_id": inline_message_id,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if reply_markup is not None:
            params["reply_markup"] = serialize(reply_markup)

        return await self.call("editMessageMedia", **params)

    async def edit_message_reply_markup(
        self,
        *,
        chat_id: Optional[int] = None,
        message_id: Optional[int] = None,
        inline_message_id: Optional[str] = None,
        reply_markup: Optional[Any] = None,
        remove_keyboard: bool = False,
    ) -> Any:
        """
        Меняет или убирает кнопки под сообщением.

        Нужна одна из пар: (chat_id, message_id) или inline_message_id.

        Пример:
            from aiowbchat.types import InlineKeyboardMarkup, InlineKeyboardButton

            markup = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="OK", callback_data="ok")],
            ])
            await bot.edit_message_reply_markup(
                chat_id=123, message_id=42, reply_markup=markup,
            )

        :param chat_id: Номер чата; нужен вместе с message_id.
        :param message_id: Номер сообщения.
        :param inline_message_id: Сообщение, отправленное inline;
            вместо chat_id и message_id.
        :param reply_markup: Новые кнопки (InlineKeyboardMarkup).
        :param remove_keyboard: Принудительно снять кнопки
            (перекрывает reply_markup).
        :return: Объект Message (при правке обычного сообщения)
            или True (при правке inline-сообщения).
        """
        params: dict[str, Any] = {}

        scalar = {
            "chat_id": chat_id,
            "message_id": message_id,
            "inline_message_id": inline_message_id,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if remove_keyboard:
            # Ничего не передаём — сервис снимает кнопки.
            pass
        elif reply_markup is not None:
            params["reply_markup"] = serialize(reply_markup)
        # если ни remove_keyboard, ни reply_markup — тоже снимаем (ничего не шлём)

        return await self.call("editMessageReplyMarkup", **params)

    async def edit_ephemeral_message_text(
        self,
        chat_id: int,
        receiver_user_id: int,
        ephemeral_message_id: int,
        text: str,
        *,
        parse_mode: Optional[str] = None,
        entities: Optional[list[dict]] = None,
        reply_markup: Optional[Any] = None,
        request_key: Optional[str] = None,
    ) -> Any:
        """
        Меняет текст эфемерного сообщения бота.

        Кнопки — те, что в reply_markup; без него кнопок не остаётся.

        :param chat_id: Номер чата. @username не принимается.
        :param receiver_user_id: Кому оно отправлено.
        :param ephemeral_message_id: Его номер.
        :param text: Новый текст.
        :param parse_mode: MarkdownV2, Markdown или HTML.
        :param entities: Выделения (если нет parse_mode).
        :param reply_markup: Кнопки (InlineKeyboardMarkup);
            кнопка страницы не принимается.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: Объект Message или True.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "receiver_user_id": receiver_user_id,
            "ephemeral_message_id": ephemeral_message_id,
            "text": text,
        }

        scalar = {
            "parse_mode": parse_mode,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        complex_ = {
            "entities": entities,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("editEphemeralMessageText", **params)

    async def edit_ephemeral_message_reply_markup(
        self,
        chat_id: int,
        receiver_user_id: int,
        ephemeral_message_id: int,
        *,
        reply_markup: Optional[Any] = None,
        request_key: Optional[str] = None,
    ) -> Any:
        """
        Меняет кнопки эфемерного сообщения бота.

        :param chat_id: Номер чата. @username не принимается.
        :param receiver_user_id: Кому оно отправлено.
        :param ephemeral_message_id: Его номер.
        :param reply_markup: Кнопки (InlineKeyboardMarkup);
            без него кнопок не остаётся.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: Объект Message или True.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "receiver_user_id": receiver_user_id,
            "ephemeral_message_id": ephemeral_message_id,
        }
        if reply_markup is not None:
            params["reply_markup"] = serialize(reply_markup)
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("editEphemeralMessageReplyMarkup", **params)

    async def delete_ephemeral_message(
        self,
        chat_id: int,
        receiver_user_id: int,
        ephemeral_message_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Убирает эфемерное сообщение бота.

        :param chat_id: Номер чата. @username не принимается.
        :param receiver_user_id: Кому оно отправлено.
        :param ephemeral_message_id: Его номер.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "receiver_user_id": receiver_user_id,
            "ephemeral_message_id": ephemeral_message_id,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("deleteEphemeralMessage", **params) 