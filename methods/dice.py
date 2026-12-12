from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class DiceEmoji:
    """Допустимые значения параметра emoji для sendDice."""

    DICE = "🎲"          # 1–6
    DART = "🎯"          # 1–6, 6 — в яблочко
    COIN = "🪙"          # 1–2


class DiceMixin:
    async def send_dice(
        self,
        chat_id: int,
        *,
        emoji: Optional[str] = None,
        request_key: Optional[str] = None,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет игру, исход которой выбрасывает сервис.

        Есть 🎲 (1–6), 🎯 (1–6, 6 — в яблочко) и 🪙 (1–2, наша монетка);
        остальные игры Telegram пока не включены — 400 с их списком.
        Ответ несёт выпавшее число. Если число прочесть не удалось,
        это 502 при уже отправленном сообщении: с тем же request_key
        повтор только читает его, без request_key он бросил бы вторую игру.

        :param chat_id: Номер чата. @username не принимается.
        :param emoji: Игра: 🎲 (по умолчанию), 🎯 или 🪙.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с dice).
        """
        params: dict[str, Any] = {"chat_id": chat_id}

        scalar = {
            "emoji": emoji,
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

        return await self.call("sendDice", **params) 