from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class ChecklistsMixin:
    async def send_checklist(
        self,
        chat_id: int,
        checklist: dict,
        *,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет список задач.

        :param chat_id: Номер чата. @username не принимается.
        :param checklist: Объект InputChecklist.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с checklist).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "checklist": serialize(checklist),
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

        complex_ = {
            "reply_parameters": reply_parameters,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("sendChecklist", **params)

    async def edit_message_checklist(
        self,
        chat_id: int,
        message_id: int,
        checklist: dict,
        *,
        reply_markup: Optional[dict] = None,
    ) -> dict:
        """
        Заменяет список задач бота.

        Отметки сохраняются у задач, номера которых остались.

        :param chat_id: Номер чата. @username не принимается.
        :param message_id: Номер сообщения со списком.
        :param checklist: Новый список (InputChecklist).
        :param reply_markup: Новые кнопки (InlineKeyboardMarkup);
            без них прежние остаются.
        :return: Объект Message (с checklist).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_id": message_id,
            "checklist": serialize(checklist),
        }
        if reply_markup is not None:
            params["reply_markup"] = serialize(reply_markup)
        return await self.call("editMessageChecklist", **params) 