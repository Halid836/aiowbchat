from __future__ import annotations

from typing import Any

from ..utils import serialize


class WebAppMixin:
    async def answer_web_app_query(
        self,
        web_app_query_id: str,
        result: Any,
    ) -> dict:
        """
        Отвечает на запрос страницы бота: сообщение от имени бота.

        Ответ страницы — текст: файла у него нет.

        :param web_app_query_id: query_id из данных запуска.
        :param result: InlineQueryResult — результат типа article.
        :return: Объект WebAppAnswer (raw dict).
        """
        serialized_result = (
            result.to_dict() if hasattr(result, "to_dict") else result
        )
        return await self.call(
            "answerWebAppQuery",
            web_app_query_id=web_app_query_id,
            result=serialize(serialized_result),
        ) 