from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class SendMessageMixin:
    async def send_message(
        self,
        chat_id: int,
        text: str,
        *,
        parse_mode: Optional[str] = None,
        entities: Optional[list[dict]] = None,
        link_preview_options: Optional[dict] = None,
        disable_web_page_preview: Optional[bool] = None,
        ephemeral_message_parameters: Optional[dict] = None,
        receiver_user_id: Optional[int] = None,
        callback_query_id: Optional[str] = None,
        request_key: Optional[str] = None,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет текст.

        Если бот перед этим вёл черновик в этом чате (sendMessageDraft),
        сообщение занимает его место.

        :param chat_id: Номер чата (личный чат — id человека). @username не принимается.
        :param text: Текст до 4096 единиц UTF-16.
        :param parse_mode: MarkdownV2, Markdown или HTML.
        :param entities: Выделения (если нет parse_mode).
        :param link_preview_options: Предпросмотр ссылки (LinkPreviewOptions).
        :param disable_web_page_preview: Короткая запись link_preview_options.is_disabled.
        :param ephemeral_message_parameters: Эфемерное сообщение в группе.
        :param receiver_user_id: Короткая запись ephemeral_message_parameters.receiver_user_id.
        :param callback_query_id: Короткая запись ephemeral_message_parameters.callback_query_id.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают (ReplyParameters).
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура (ReplyMarkup).
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message.
        """
        params: dict[str, Any] = {"chat_id": chat_id, "text": text}

        scalar = {
            "parse_mode": parse_mode,
            "disable_web_page_preview": disable_web_page_preview,
            "receiver_user_id": receiver_user_id,
            "callback_query_id": callback_query_id,
            "request_key": request_key,
            "message_thread_id": message_thread_id,
            "reply_to_message_id": reply_to_message_id,
            "protect_content": protect_content,
            "disable_notification": disable_notification,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        complex_ = {
            "entities": entities,
            "link_preview_options": link_preview_options,
            "ephemeral_message_parameters": ephemeral_message_parameters,
            "reply_parameters": reply_parameters,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("sendMessage", **params)

    async def send_message_draft(
        self,
        chat_id: int,
        draft_id: int,
        text: str,
        *,
        parse_mode: Optional[str] = None,
        entities: Optional[list[dict]] = None,
        can_stop: Optional[bool] = None,
        keep_on_stop: Optional[bool] = None,
    ) -> dict:
        """
        Показывает набираемый ответ черновиком; каждый вызов —
        следующая версия текста.

        Следующее sendMessage в этом чате занимает место черновика.

        :param chat_id: Номер чата. @username не принимается.
        :param draft_id: Номер черновика, не 0; новый номер — новый черновик.
        :param text: Весь текст черновика на этот момент.
        :param parse_mode: MarkdownV2, Markdown или HTML.
        :param entities: Выделения (если нет parse_mode).
        :param can_stop: В личном чате человек может остановить черновик
            кнопкой «Стоп»; в группе признак не действует.
        :param keep_on_stop: Остановленный черновик остаётся у людей как есть,
            пока его не заменит sendMessage.
        :return: Объект Message.
        """
        if draft_id == 0:
            raise ValueError("draft_id не может быть 0")

        params: dict[str, Any] = {
            "chat_id": chat_id,
            "draft_id": draft_id,
            "text": text,
        }

        scalar = {
            "parse_mode": parse_mode,
            "can_stop": can_stop,
            "keep_on_stop": keep_on_stop,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if entities is not None:
            params["entities"] = serialize(entities)

        return await self.call("sendMessageDraft", **params) 