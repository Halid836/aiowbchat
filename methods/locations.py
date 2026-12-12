from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class LocationsMixin:
    async def send_location(
        self,
        chat_id: int,
        latitude: float,
        longitude: float,
        *,
        horizontal_accuracy: Optional[float] = None,
        live_period: Optional[int] = None,
        heading: Optional[int] = None,
        proximity_alert_radius: Optional[int] = None,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет место или делится им в реальном времени.

        С live_period место обновляется правкой. Сервис предлагает те же
        сроки, что приложение человека: 15 минут, час, 8 часов или до
        остановки. Срок между ними округляется вверх до предложенного;
        срок длиннее 8 часов (до суток) ставится на 8 часов и сразу
        продлевается до заданного. Ответ называет срок, который вышел.

        :param chat_id: Номер чата. @username не принимается.
        :param latitude: Широта, градусы.
        :param longitude: Долгота, градусы.
        :param horizontal_accuracy: Точность, метры, 0–1500.
        :param live_period: Сколько секунд место обновляется:
            60–86400, или 2147483647 — до остановки.
        :param heading: Направление движения, 1–360 градусов;
            только с live_period.
        :param proximity_alert_radius: На каком расстоянии предупреждать
            о приближении, 1–100000 метров; только с live_period.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с location).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "latitude": latitude,
            "longitude": longitude,
        }

        scalar = {
            "horizontal_accuracy": horizontal_accuracy,
            "live_period": live_period,
            "heading": heading,
            "proximity_alert_radius": proximity_alert_radius,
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

        return await self.call("sendLocation", **params)

    async def edit_message_live_location(
        self,
        latitude: float,
        longitude: float,
        *,
        chat_id: Optional[int] = None,
        message_id: Optional[int] = None,
        inline_message_id: Optional[str] = None,
        horizontal_accuracy: Optional[float] = None,
        live_period: Optional[int] = None,
        heading: Optional[int] = None,
        proximity_alert_radius: Optional[int] = None,
        reply_markup: Optional[dict] = None,
    ) -> Any:
        """
        Обновляет место, которым бот делится в реальном времени.

        Только своё сообщение в чате, пока место живо. live_period может
        только продлить срок, не больше чем на сутки за раз; без него
        срок прежний.

        :param latitude: Широта, градусы.
        :param longitude: Долгота, градусы.
        :param chat_id: Номер чата.
        :param message_id: Номер сообщения.
        :param inline_message_id: Сообщения, отправленные inline, мест
            не несут: 400.
        :param horizontal_accuracy: Точность, метры, 0–1500.
        :param live_period: Новый срок от отправки, секунды,
            или 2147483647 — до остановки.
        :param heading: Направление движения, 1–360 градусов.
        :param proximity_alert_radius: На каком расстоянии предупреждать
            о приближении, 0–100000 метров; 0 — не предупреждать.
        :param reply_markup: Новые кнопки (InlineKeyboardMarkup);
            без них прежние остаются.
        :return: Объект Message (при правке обычного сообщения)
            или True (при правке inline-сообщения).
        """
        params: dict[str, Any] = {
            "latitude": latitude,
            "longitude": longitude,
        }

        scalar = {
            "chat_id": chat_id,
            "message_id": message_id,
            "inline_message_id": inline_message_id,
            "horizontal_accuracy": horizontal_accuracy,
            "live_period": live_period,
            "heading": heading,
            "proximity_alert_radius": proximity_alert_radius,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if reply_markup is not None:
            params["reply_markup"] = serialize(reply_markup)

        return await self.call("editMessageLiveLocation", **params)

    async def stop_message_live_location(
        self,
        *,
        chat_id: Optional[int] = None,
        message_id: Optional[int] = None,
        inline_message_id: Optional[str] = None,
        reply_markup: Optional[dict] = None,
    ) -> Any:
        """
        Останавливает место в реальном времени.

        :param chat_id: Номер чата.
        :param message_id: Номер сообщения.
        :param inline_message_id: Сообщения, отправленные inline, мест
            не несут: 400.
        :param reply_markup: Новые кнопки (InlineKeyboardMarkup);
            без них прежние остаются.
        :return: Объект Message (при остановке в обычном сообщении)
            или True (при inline-сообщении).
        """
        params: dict[str, Any] = {}

        scalar = {
            "chat_id": chat_id,
            "message_id": message_id,
            "inline_message_id": inline_message_id,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        if reply_markup is not None:
            params["reply_markup"] = serialize(reply_markup)

        return await self.call("stopMessageLiveLocation", **params)

    async def send_venue(
        self,
        chat_id: int,
        latitude: float,
        longitude: float,
        title: str,
        address: str,
        *,
        foursquare_id: Optional[str] = None,
        foursquare_type: Optional[str] = None,
        google_place_id: Optional[str] = None,
        google_place_type: Optional[str] = None,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет место с названием и адресом.

        Приложение, которое мест с названием не знает, получает от сервиса
        обычное место, а название и адрес — текстом.

        :param chat_id: Номер чата. @username не принимается.
        :param latitude: Широта, градусы.
        :param longitude: Долгота, градусы.
        :param title: Название, 1–256 символов.
        :param address: Адрес, до 256 символов.
        :param foursquare_id: Принимается и не хранится.
        :param foursquare_type: Принимается и не хранится.
        :param google_place_id: Принимается и не хранится.
        :param google_place_type: Принимается и не хранится.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с venue).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "latitude": latitude,
            "longitude": longitude,
            "title": title,
            "address": address,
        }

        scalar = {
            "foursquare_id": foursquare_id,
            "foursquare_type": foursquare_type,
            "google_place_id": google_place_id,
            "google_place_type": google_place_type,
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

        return await self.call("sendVenue", **params) 