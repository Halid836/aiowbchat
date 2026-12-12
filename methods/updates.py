from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class UpdatesMixin:
    async def get_updates(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        timeout: Optional[int] = None,
        allowed_updates: Optional[list[str]] = None,
    ) -> list[dict]:
        """
        Забирает обновления опросом.

        Обновления подтверждаются сдвигом offset: вызов с
        offset = update_id + 1 подтверждает всё до него. Обновления
        видов, которых бот не просил, подтверждаются без показа.
        Одновременно ждёт один вызов бота, второй прерывает первый
        ответом 409.

        :param offset: С какого update_id читать; всё меньшее подтверждается.
        :param limit: Сколько обновлений отдать, от 1 до 100; по умолчанию 100.
        :param timeout: Сколько секунд ждать новых, от 0 до 50; по умолчанию 0.
        :param allowed_updates: Какие виды обновлений нужны
            (message, callback_query и другие). Не задан или пуст — все,
            кроме message_reaction и chat_member.
        :return: Список Update (raw dict).
        """
        params: dict[str, Any] = {}

        scalar = {
            "offset": offset,
            "limit": limit,
            "timeout": timeout,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if allowed_updates is not None:
            params["allowed_updates"] = serialize(allowed_updates)

        return await self.call("getUpdates", **params)

    async def set_webhook(
        self,
        url: str,
        *,
        secret_token: Optional[str] = None,
        max_connections: Optional[int] = None,
        allowed_updates: Optional[list[str]] = None,
        drop_pending_updates: Optional[bool] = None,
        certificate: Optional[str] = None,
        ip_address: Optional[str] = None,
    ) -> bool:
        """
        Задаёт адрес, на который сервис присылает обновления.

        Доставка идёт POST-ом на адрес бота, по одному обновлению
        в JSON, по порядку; адрес должен ответить 200 на каждое.
        Секрет приходит в заголовке X-Telegram-Bot-Api-Secret-Token.
        Пустой url равносилен deleteWebhook. На шлюзе без вебхуков
        метод отвечает 400.

        :param url: Адрес https. Пустой — снять вебхук.
        :param secret_token: Секрет до 256 знаков из A-Z, a-z, 0-9, _, -.
            Не задан — сервис выберет сам и заголовка не будет.
        :param max_connections: Сколько доставок могут идти одновременно,
            от 1 до 100; по умолчанию 40.
        :param allowed_updates: Какие виды обновлений присылать;
            не задан — те, что были заданы раньше, иначе все, кроме
            message_reaction и chat_member.
        :param drop_pending_updates: Отбросить обновления, которые ещё
            не доставлены.
        :param certificate: Свой сертификат не поддерживается:
            сервис доверяет только подписанным публичным центром,
            с этим параметром — 400.
        :param ip_address: Не поддерживается: сервис идёт на адрес,
            в который разрешается имя; непустой — 400.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"url": url}

        scalar = {
            "secret_token": secret_token,
            "max_connections": max_connections,
            "drop_pending_updates": drop_pending_updates,
            "certificate": certificate,
            "ip_address": ip_address,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if allowed_updates is not None:
            params["allowed_updates"] = serialize(allowed_updates)

        return await self.call("setWebhook", **params)

    async def delete_webhook(
        self,
        *,
        drop_pending_updates: Optional[bool] = None,
    ) -> bool:
        """
        Снимает вебхук.

        :param drop_pending_updates: Отбросить обновления, которые ещё
            не доставлены.
        :return: True при успехе.
        """
        params: dict[str, Any] = {}
        if drop_pending_updates is not None:
            params["drop_pending_updates"] = drop_pending_updates
        return await self.call("deleteWebhook", **params)

    async def get_webhook_info(self) -> dict:
        """
        Состояние вебхука: адрес, очередь, последняя ошибка.

        :return: Объект WebhookInfo (raw dict).
        """
        return await self.call("getWebhookInfo")

    async def close(self) -> bool:
        """
        Бот отпускает своё соединение с сервисом.

        Шлюз закрывает соединение бота до любого метода; соединение
        откроется снова первым же вызовом.

        :return: True при успехе.
        """
        return await self.call("close")

    async def log_out(self) -> bool:
        """
        То же, что close.

        :return: True при успехе.
        """
        return await self.call("logOut") 