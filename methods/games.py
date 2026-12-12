from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class GamesMixin:
    async def send_game(
        self,
        chat_id: int,
        game_short_name: str,
        *,
        request_key: Optional[str] = None,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет игру бота: карточку и кнопку, которая её запускает.

        Игру заводит сам бот методом setMyGame. Карточку — название,
        описание, фото — пишет сервис. Без reply_markup под сообщением
        одна кнопка «Play <название>», и клиент показывает её на языке
        человека; свои кнопки начинаются с callback_game, и других таких
        под сообщением нет. Кнопка открывает страницу игры, а данные
        запуска называют игру и сообщение (getLaunchUser, поле game).

        :param chat_id: Номер чата. @username не принимается.
        :param game_short_name: Короткое имя игры бота.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с game).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "game_short_name": game_short_name,
        }

        scalar = {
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
            "reply_parameters": reply_parameters,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("sendGame", **params) 