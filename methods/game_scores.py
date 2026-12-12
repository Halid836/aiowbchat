from __future__ import annotations

from typing import Any, Optional


class GameScoresMixin:
    async def set_game_score(
        self,
        user_id: int,
        score: int,
        *,
        force: Optional[bool] = None,
        disable_edit_message: Optional[bool] = None,
        chat_id: Optional[int] = None,
        message_id: Optional[int] = None,
        inline_message_id: Optional[str] = None,
    ) -> Any:
        """
        Задаёт очки игрока в игре.

        Очки ведутся на табло: у сообщений игры, которые бот отправил
        в чат, — одно на чат и игру; у сообщения, отправленного через
        бота в inline-режиме, — своё. Новый счёт меньше прежнего или
        равный ему — 400 BOT_SCORE_NOT_MODIFIED, если не задан force.
        Изменение счёта сервис отмечает в чате служебным сообщением
        от имени игрока, пока он состоит в чате; disable_edit_message
        отметку не ставит. Сообщение игры не меняется. Ответ — сообщение
        игры, у inline — true. Копия игры (пересланное сообщение) табло
        не имеет.

        :param user_id: Номер человека.
        :param score: Очки, от 0 до 2147483647.
        :param force: Записать и меньший счёт.
        :param disable_edit_message: Не отмечать новый счёт в чате.
        :param chat_id: Чат сообщения игры, если нет inline_message_id.
        :param message_id: Номер сообщения игры, если нет inline_message_id.
        :param inline_message_id: Сообщение игры, отправленное через бота.
        :return: Объект Message (при обычном сообщении) или True (inline).
        """
        params: dict[str, Any] = {
            "user_id": user_id,
            "score": score,
        }

        scalar = {
            "force": force,
            "disable_edit_message": disable_edit_message,
            "chat_id": chat_id,
            "message_id": message_id,
            "inline_message_id": inline_message_id,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("setGameScore", **params)

    async def get_game_high_scores(
        self,
        user_id: int,
        *,
        chat_id: Optional[int] = None,
        message_id: Optional[int] = None,
        inline_message_id: Optional[str] = None,
    ) -> list[dict]:
        """
        Очки вокруг игрока и три лучших.

        Как у образца: игрок, по двое соседей выше и ниже его
        и первые три места.

        :param user_id: Номер человека.
        :param chat_id: Чат сообщения игры, если нет inline_message_id.
        :param message_id: Номер сообщения игры, если нет inline_message_id.
        :param inline_message_id: Сообщение игры, отправленное через бота.
        :return: Список GameHighScore.
        """
        params: dict[str, Any] = {"user_id": user_id}

        scalar = {
            "chat_id": chat_id,
            "message_id": message_id,
            "inline_message_id": inline_message_id,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("getGameHighScores", **params) 