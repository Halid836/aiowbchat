from __future__ import annotations

from typing import Any

from ..utils import serialize


class DeletingMixin:
    async def delete_message(
        self,
        chat_id: int,
        message_id: int,
    ) -> bool:
        """
        Удаляет сообщение.

        Своё сообщение — всегда. Чужое — с правом удалять чужие;
        в личном чате бот удаляет сообщение человека у обоих.

        :param chat_id: Номер чата. @username не принимается.
        :param message_id: Номер сообщения.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_id": message_id,
        }
        return await self.call("deleteMessage", **params)

    async def delete_messages(
        self,
        chat_id: int,
        message_ids: list[int],
    ) -> bool:
        """
        Удаляет до 100 сообщений.

        Список читается целиком до первого удаления. Сообщения,
        которые удалить нельзя, пропускаются.

        :param chat_id: Номер чата. @username не принимается.
        :param message_ids: Номера сообщений, от 1 до 100.
        :return: True при успехе.
        """
        if not message_ids or len(message_ids) > 100:
            raise ValueError("message_ids: от 1 до 100 номеров")

        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_ids": serialize(message_ids),
        }
        return await self.call("deleteMessages", **params) 