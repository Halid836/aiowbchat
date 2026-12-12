from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class InlineMixin:
    async def answer_inline_query(
        self,
        inline_query_id: str,
        results: list,
        *,
        next_offset: Optional[str] = None,
        cache_time: Optional[int] = None,
        is_personal: Optional[bool] = None,
        button: Optional[Any] = None,
        switch_pm_text: Optional[str] = None,
        switch_pm_parameter: Optional[str] = None,
    ) -> bool:
        """
        Отвечает на inline-запрос списком результатов.

        :param inline_query_id: id запроса из inline_query.
        :param results: Результаты (InlineQueryResult или dict).
        :param next_offset: Смещение следующей страницы; пусто — страниц больше нет.
        :param cache_time: Сколько секунд хранить ответ; по умолчанию 300.
        :param is_personal: Ответ только этому человеку.
        :param button: InlineQueryResultsButton — кнопка над результатами.
        :param switch_pm_text: Старая запись button.text.
        :param switch_pm_parameter: Старая запись button.start_parameter.
        :return: True при успехе.
        """
        # Сериализуем результаты: поддерживаем и объекты, и dict.
        serialized_results = [
            r.to_dict() if hasattr(r, "to_dict") else r for r in results
        ]

        params: dict[str, Any] = {
            "inline_query_id": inline_query_id,
            "results": serialize(serialized_results),
        }

        scalar = {
            "next_offset": next_offset,
            "cache_time": cache_time,
            "is_personal": is_personal,
            "switch_pm_text": switch_pm_text,
            "switch_pm_parameter": switch_pm_parameter,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if button is not None:
            params["button"] = serialize(button)

        return await self.call("answerInlineQuery", **params) 