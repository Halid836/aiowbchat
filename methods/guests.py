from __future__ import annotations

from typing import Any

from ..utils import serialize


class GuestsMixin:
    async def answer_guest_query(
        self,
        guest_query_id: str,
        result: Any,
    ) -> dict:
        """
        Отвечает на вызов гостем: сообщение бота в чате, где его нет,
        с подписью, кто его позвал.

        Человек упомянул бота в чате, где бота нет, и бот получил
        guest_message с guest_query_id. Ответ — один, в течение пяти
        минут после вызова; это текст с кнопками (без страниц), файла
        у него нет. Ответ отвечает на сообщение вызова, называет
        вызвавшего (guest_bot_caller_user) и получает inline_message_id:
        бот правит его только по этому номеру.

        :param guest_query_id: guest_query_id из guest_message.
        :param result: InlineQueryResult — результат типа article.
        :return: Объект SentGuestMessage (raw dict).
        """
        serialized_result = (
            result.to_dict() if hasattr(result, "to_dict") else result
        )
        return await self.call(
            "answerGuestQuery",
            guest_query_id=guest_query_id,
            result=serialize(serialized_result),
        ) 