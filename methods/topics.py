from __future__ import annotations

from typing import Any, Optional


class TopicsMixin:
    async def create_forum_topic(
        self,
        chat_id: int,
        name: str,
        *,
        icon_color: Optional[int] = None,
        icon_custom_emoji_id: Optional[str] = None,
        request_key: Optional[str] = None,
    ) -> dict:
        """
        Создаёт тему форума.

        :param chat_id: Номер чата. @username не принимается.
        :param name: Название, до 128 знаков.
        :param icon_color: Цвет значка: 7322096, 16766590, 13338331,
            9367192, 16749490 или 16478047.
        :param icon_custom_emoji_id: Эмодзи значка.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: Объект ForumTopic.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "name": name,
        }

        scalar = {
            "icon_color": icon_color,
            "icon_custom_emoji_id": icon_custom_emoji_id,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("createForumTopic", **params)

    async def edit_forum_topic(
        self,
        chat_id: int,
        message_thread_id: int,
        *,
        name: Optional[str] = None,
        icon_custom_emoji_id: Optional[str] = None,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Меняет тему форума.

        :param chat_id: Номер чата. @username не принимается.
        :param message_thread_id: Тема.
        :param name: Новое название.
        :param icon_custom_emoji_id: Эмодзи значка; пустая строка убирает его.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_thread_id": message_thread_id,
        }

        scalar = {
            "name": name,
            "icon_custom_emoji_id": icon_custom_emoji_id,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("editForumTopic", **params)

    async def close_forum_topic(
        self,
        chat_id: int,
        message_thread_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Закрывает тему.

        :param chat_id: Номер чата. @username не принимается.
        :param message_thread_id: Тема.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_thread_id": message_thread_id,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("closeForumTopic", **params)

    async def reopen_forum_topic(
        self,
        chat_id: int,
        message_thread_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Открывает тему снова.

        :param chat_id: Номер чата. @username не принимается.
        :param message_thread_id: Тема.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_thread_id": message_thread_id,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("reopenForumTopic", **params)

    async def delete_forum_topic(
        self,
        chat_id: int,
        message_thread_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Удаляет тему со всеми её сообщениями.

        :param chat_id: Номер чата. @username не принимается.
        :param message_thread_id: Тема.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_thread_id": message_thread_id,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("deleteForumTopic", **params)

    async def edit_general_forum_topic(
        self,
        chat_id: int,
        name: str,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Переименовывает тему General.

        :param chat_id: Номер чата. @username не принимается.
        :param name: Новое название.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "name": name,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("editGeneralForumTopic", **params)

    async def close_general_forum_topic(
        self,
        chat_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Закрывает тему General.

        :param chat_id: Номер чата. @username не принимается.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"chat_id": chat_id}
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("closeGeneralForumTopic", **params)

    async def reopen_general_forum_topic(
        self,
        chat_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Открывает тему General снова.

        :param chat_id: Номер чата. @username не принимается.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"chat_id": chat_id}
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("reopenGeneralForumTopic", **params)

    async def hide_general_forum_topic(
        self,
        chat_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Скрывает тему General (и закрывает её).

        :param chat_id: Номер чата. @username не принимается.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"chat_id": chat_id}
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("hideGeneralForumTopic", **params)

    async def unhide_general_forum_topic(
        self,
        chat_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Показывает тему General снова.

        :param chat_id: Номер чата. @username не принимается.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"chat_id": chat_id}
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("unhideGeneralForumTopic", **params) 