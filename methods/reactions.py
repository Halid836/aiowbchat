from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class ReactionsMixin:
    async def set_message_reaction(
        self,
        chat_id: int,
        message_id: int,
        *,
        reaction: Optional[list[dict]] = None,
        is_big: Optional[bool] = None,
    ) -> bool:
        """
        Ставит реакции бота на сообщение, которое он читает.

        Список задаёт реакции целиком одним действием: ставится весь
        или не ставится совсем. Пустой список снимает все. Реакция
        custom_emoji — по custom_emoji_id из обновлений и стикеров
        (<набор>_<файл>); примет ли её сервис, решает он.
        Платных реакций нет: 400.

        :param chat_id: Номер чата. @username не принимается.
        :param message_id: Номер сообщения.
        :param reaction: Список ReactionType (пустой — снять все).
        :param is_big: Принимается; большую анимацию показывает устройство,
            сервис её не хранит.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_id": message_id,
        }
        if reaction is not None:
            params["reaction"] = serialize(reaction)
        if is_big is not None:
            params["is_big"] = is_big
        return await self.call("setMessageReaction", **params) 