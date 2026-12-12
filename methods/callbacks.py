from __future__ import annotations

from typing import Any, Optional


class CallbacksMixin:
    async def answer_callback_query(
        self,
        callback_query_id: str,
        *,
        text: Optional[str] = None,
        show_alert: Optional[bool] = None,
        url: Optional[str] = None,
        cache_time: Optional[int] = None,
    ) -> bool:
        """
        Отвечает на нажатие кнопки.

        Без text и url нажатие просто закрывается: человек не видит ничего.

        :param callback_query_id: id нажатия из callback_query.
        :param text: Что показать человеку.
        :param show_alert: Показать окном, а не короткой подсказкой.
        :param url: Адрес, который откроется у человека.
        :param cache_time: Принимается и ничего не меняет.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"callback_query_id": callback_query_id}

        scalar = {
            "text": text,
            "show_alert": show_alert,
            "url": url,
            "cache_time": cache_time,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("answerCallbackQuery", **params) 