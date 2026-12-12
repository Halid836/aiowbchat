from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class ChatsMixin:
    async def get_chat(self, chat_id: int) -> dict:
        """
        Описание чата, где состоит бот.

        О чужом чате отвечает ошибкой, как о несуществующем.
        У личного чата только человек.

        :param chat_id: Номер чата. @username не принимается.
        :return: Объект Chat (raw dict).
        """
        return await self.call("getChat", chat_id=chat_id)

    async def get_chat_member(self, chat_id: int, user_id: int) -> dict:
        """
        Место одного человека в чате.

        :param chat_id: Номер чата. @username не принимается.
        :param user_id: Номер человека.
        :return: Объект ChatMember (raw dict).
        """
        return await self.call(
            "getChatMember",
            chat_id=chat_id,
            user_id=user_id,
        )

    async def get_chat_administrators(
        self,
        chat_id: int,
        *,
        return_bots: Optional[bool] = None,
    ) -> list[dict]:
        """
        Владелец и администраторы, не больше 100.

        :param chat_id: Номер чата. @username не принимается.
        :param return_bots: Вернуть и других ботов-администраторов;
            без этого — людей и самого бота, если он администратор.
        :return: Список ChatMember (raw dict).
        """
        params: dict[str, Any] = {"chat_id": chat_id}
        if return_bots is not None:
            params["return_bots"] = return_bots
        return await self.call("getChatAdministrators", **params)

    async def ban_chat_member(
        self,
        chat_id: int,
        user_id: int,
        *,
        until_date: Optional[int] = None,
        revoke_messages: Optional[bool] = None,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Банит человека в чате.

        Бот-администратор правит группу так же, как человек-администратор:
        без права 403, владельца и старшего администратора тронуть нельзя.
        until_date: нет, 0, прошлое, ближе 30 секунд и дальше 366 дней —
        навсегда. С request_key правило читается на момент первого вызова.

        :param chat_id: Номер чата. @username не принимается.
        :param user_id: Номер человека.
        :param until_date: До какого момента, unix-секунды.
        :param revoke_messages: Удалить и сообщения человека.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "user_id": user_id,
        }

        scalar = {
            "until_date": until_date,
            "revoke_messages": revoke_messages,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("banChatMember", **params)

    async def unban_chat_member(
        self,
        chat_id: int,
        user_id: int,
        *,
        only_if_banned: Optional[bool] = None,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Снимает бан.

        Без only_if_banned ещё и убирает из чата того, кто в нём,
        одним действием под одним request_key.

        :param chat_id: Номер чата. @username не принимается.
        :param user_id: Номер человека.
        :param only_if_banned: Только снять бан, никого не убирая.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "user_id": user_id,
        }

        scalar = {
            "only_if_banned": only_if_banned,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("unbanChatMember", **params)

    async def restrict_chat_member(
        self,
        chat_id: int,
        user_id: int,
        permissions: Any,
        *,
        until_date: Optional[int] = None,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Ограничивает человека.

        Чего permissions не разрешает, то отнято; всё разрешено —
        ограничение снято. Право отправлять файлы одно: его задаёт
        can_send_media_messages или все шесть флагов по видам файлов
        одинаково, иначе 400. can_send_other_messages и can_send_polls
        не читаются.

        :param chat_id: Номер чата. @username не принимается.
        :param user_id: Номер человека.
        :param permissions: ChatPermissions — что человеку разрешено.
        :param until_date: До какого момента, unix-секунды.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "user_id": user_id,
            "permissions": serialize(permissions),
        }

        scalar = {
            "until_date": until_date,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("restrictChatMember", **params)

    async def set_chat_permissions(
        self,
        chat_id: int,
        permissions: Any,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Меняет только названные права.

        can_send_messages задаёт и реакции, звонки и голос.

        :param chat_id: Номер чата. @username не принимается.
        :param permissions: ChatPermissions — что участникам разрешено;
            нужно назвать хотя бы одно право.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "permissions": serialize(permissions),
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("setChatPermissions", **params)

    async def promote_chat_member(
        self,
        chat_id: int,
        user_id: int,
        *,
        is_anonymous: Optional[bool] = None,
        can_manage_chat: Optional[bool] = None,
        can_change_info: Optional[bool] = None,
        can_post_messages: Optional[bool] = None,
        can_edit_messages: Optional[bool] = None,
        can_delete_messages: Optional[bool] = None,
        can_restrict_members: Optional[bool] = None,
        can_invite_users: Optional[bool] = None,
        can_pin_messages: Optional[bool] = None,
        can_promote_members: Optional[bool] = None,
        can_manage_topics: Optional[bool] = None,
        can_manage_video_chats: Optional[bool] = None,
        custom_title: Optional[str] = None,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Назначает или снимает администратора.

        :param chat_id: Номер чата. @username не принимается.
        :param user_id: Номер человека.
        :param is_anonymous: Администратор действует анонимно.
        :param can_manage_chat: Администратор без особых прав.
        :param can_change_info: Менять описание чата.
        :param can_post_messages: Писать в канал.
        :param can_edit_messages: Править чужие сообщения.
        :param can_delete_messages: Удалять чужие сообщения.
        :param can_restrict_members: Банить и ограничивать.
        :param can_invite_users: Приглашать людей.
        :param can_pin_messages: Закреплять сообщения.
        :param can_promote_members: Назначать администраторов.
        :param can_manage_topics: Управлять темами форума.
        :param can_manage_video_chats: Управлять звонками в чате.
        :param custom_title: Звание администратора; не задано —
            остаётся прежнее.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "user_id": user_id,
        }

        scalar = {
            "is_anonymous": is_anonymous,
            "can_manage_chat": can_manage_chat,
            "can_change_info": can_change_info,
            "can_post_messages": can_post_messages,
            "can_edit_messages": can_edit_messages,
            "can_delete_messages": can_delete_messages,
            "can_restrict_members": can_restrict_members,
            "can_invite_users": can_invite_users,
            "can_pin_messages": can_pin_messages,
            "can_promote_members": can_promote_members,
            "can_manage_topics": can_manage_topics,
            "can_manage_video_chats": can_manage_video_chats,
            "custom_title": custom_title,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("promoteChatMember", **params)

    async def set_chat_administrator_custom_title(
        self,
        chat_id: int,
        user_id: int,
        custom_title: str,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Задаёт звание администратора; права остаются как есть.

        Шлюз читает, что администратор может, и назначает его снова
        с теми же правами и новым званием.

        :param chat_id: Номер чата. @username не принимается.
        :param user_id: Номер администратора.
        :param custom_title: Звание, до 16 знаков; пустое убирает его.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "user_id": user_id,
            "custom_title": custom_title,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("setChatAdministratorCustomTitle", **params)

    async def pin_chat_message(
        self,
        chat_id: int,
        message_id: int,
        *,
        disable_notification: Optional[bool] = None,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Закрепляет сообщение.

        :param chat_id: Номер чата. @username не принимается.
        :param message_id: Номер сообщения.
        :param disable_notification: Закрепить, не уведомляя участников.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_id": message_id,
        }

        scalar = {
            "disable_notification": disable_notification,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("pinChatMessage", **params)

    async def unpin_chat_message(
        self,
        chat_id: int,
        message_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Снимает закреп с сообщения.

        :param chat_id: Номер чата. @username не принимается.
        :param message_id: Номер сообщения.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_id": message_id,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("unpinChatMessage", **params)

    async def unpin_all_chat_messages(
        self,
        chat_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Снимает все закрепы, которые видит бот.

        :param chat_id: Номер чата. @username не принимается.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"chat_id": chat_id}
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("unpinAllChatMessages", **params)

    async def approve_chat_join_request(
        self,
        chat_id: int,
        user_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Принимает заявку на вступление.

        :param chat_id: Номер чата. @username не принимается.
        :param user_id: Номер человека.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "user_id": user_id,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("approveChatJoinRequest", **params)

    async def decline_chat_join_request(
        self,
        chat_id: int,
        user_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Отклоняет заявку на вступление.

        :param chat_id: Номер чата. @username не принимается.
        :param user_id: Номер человека.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "user_id": user_id,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("declineChatJoinRequest", **params)

    async def answer_chat_join_request_query(
        self,
        query_id: str,
        result: str,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Решает заявку, о которой бот-страж чата получил запрос.

        Один раз, в течение 10 секунд после заявки, а после
        sendChatJoinRequestWebApp — 10 минут. Не ответил вовремя —
        заявку решают администраторы.

        :param query_id: query_id из chat_join_request.
        :param result: approve — принять, decline — отклонить,
            queue — оставить администраторам.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "query_id": query_id,
            "result": result,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("answerChatJoinRequestQuery", **params)

    async def send_chat_join_request_web_app(
        self,
        query_id: str,
        web_app: Any,
        *,
        request_key: Optional[str] = None,
    ) -> bool:
        """
        Показывает тому, кто просится в чат, страницу бота-стража
        до решения.

        Один раз за запрос, в течение 10 секунд после заявки;
        решение — answerChatJoinRequestQuery в течение 10 минут.

        :param query_id: query_id из chat_join_request.
        :param web_app: WebAppInfo — страница.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "query_id": query_id,
            "web_app": serialize(web_app),
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("sendChatJoinRequestWebApp", **params)

    async def create_chat_invite_link(
        self,
        chat_id: int,
        *,
        name: Optional[str] = None,
        expire_date: Optional[int] = None,
        member_limit: Optional[int] = None,
        creates_join_request: Optional[bool] = None,
        request_key: Optional[str] = None,
    ) -> dict:
        """
        Создаёт ссылку-приглашение.

        Нужно право приглашать по ссылкам. member_limit и
        creates_join_request вместе не задаются.

        :param chat_id: Номер чата. @username не принимается.
        :param name: Название ссылки, до 32 знаков.
        :param expire_date: Когда ссылка перестанет работать (Unix-секунды).
        :param member_limit: Сколько человек могут войти по ней, 1–99 999.
        :param creates_join_request: Вход по ссылке — через заявку.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: Объект ChatInviteLink.
        """
        params: dict[str, Any] = {"chat_id": chat_id}

        scalar = {
            "name": name,
            "expire_date": expire_date,
            "member_limit": member_limit,
            "creates_join_request": creates_join_request,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("createChatInviteLink", **params)

    async def edit_chat_invite_link(
        self,
        chat_id: int,
        invite_link: str,
        *,
        name: Optional[str] = None,
        expire_date: Optional[int] = None,
        member_limit: Optional[int] = None,
        creates_join_request: Optional[bool] = None,
        request_key: Optional[str] = None,
    ) -> dict:
        """
        Меняет ссылку-приглашение: только названное в вызове.

        :param chat_id: Номер чата. @username не принимается.
        :param invite_link: Ссылка.
        :param name: Название ссылки.
        :param expire_date: Когда перестанет работать; 0 — никогда.
        :param member_limit: Сколько человек могут войти по ней.
        :param creates_join_request: Вход по ссылке — через заявку.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: Объект ChatInviteLink.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "invite_link": invite_link,
        }

        scalar = {
            "name": name,
            "expire_date": expire_date,
            "member_limit": member_limit,
            "creates_join_request": creates_join_request,
            "request_key": request_key,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("editChatInviteLink", **params)

    async def revoke_chat_invite_link(
        self,
        chat_id: int,
        invite_link: str,
        *,
        request_key: Optional[str] = None,
    ) -> dict:
        """
        Отзывает ссылку-приглашение.

        Отозванная главная ссылка сразу заменяется новой.

        :param chat_id: Номер чата. @username не принимается.
        :param invite_link: Ссылка.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: Объект ChatInviteLink.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "invite_link": invite_link,
        }
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("revokeChatInviteLink", **params)

    async def export_chat_invite_link(
        self,
        chat_id: int,
        *,
        request_key: Optional[str] = None,
    ) -> dict:
        """
        Заменяет главную ссылку чата новой и отдаёт её.

        :param chat_id: Номер чата. @username не принимается.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :return: Объект ChatInviteLink.
        """
        params: dict[str, Any] = {"chat_id": chat_id}
        if request_key is not None:
            params["request_key"] = request_key
        return await self.call("exportChatInviteLink", **params) 