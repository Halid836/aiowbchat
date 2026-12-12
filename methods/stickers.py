from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class StickersMixin:
    async def send_sticker(
        self,
        chat_id: int,
        sticker: str,
        *,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[Any] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет стикер по его file_id.

        Стикер принадлежит набору сервиса: загруженный файл не
        принимается.

        :param chat_id: Номер чата. @username не принимается.
        :param sticker: file_id стикера.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с sticker).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "sticker": sticker,
        }

        scalar = {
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

        return await self.call("sendSticker", **params)

    async def upload_sticker_file(
        self,
        user_id: int,
        sticker_format: str,
        sticker: str,
    ) -> dict:
        """
        Загружает файл стикера, чтобы положить его в набор.

        :param user_id: Номер человека.
        :param sticker_format: static, animated или video.
        :param sticker: Файл стикера.
        :return: Объект File (raw dict).
        """
        return await self.call(
            "uploadStickerFile",
            user_id=user_id,
            sticker_format=sticker_format,
            sticker=sticker,
        )

    async def create_new_sticker_set(
        self,
        user_id: int,
        name: str,
        title: str,
        stickers: list,
        *,
        sticker_type: Optional[str] = None,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Создаёт набор стикеров.

        :param user_id: Номер человека.
        :param name: Короткое имя набора.
        :param title: Название набора.
        :param stickers: Список InputSticker, от 1 до 256 по умолчанию.
        :param sticker_type: regular (по умолчанию) или custom_emoji.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        serialized_stickers = [
            s.to_dict() if hasattr(s, "to_dict") else s for s in stickers
        ]

        params: dict[str, Any] = {
            "user_id": user_id,
            "name": name,
            "title": title,
            "stickers": serialize(serialized_stickers),
        }

        scalar = {
            "sticker_type": sticker_type,
            "request_key": request_key,
            "launch_data": launch_data,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("createNewStickerSet", **params)

    async def add_sticker_to_set(
        self,
        user_id: int,
        name: str,
        sticker: Any,
        *,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Добавляет стикер в набор.

        :param user_id: Номер человека.
        :param name: Короткое имя набора.
        :param sticker: InputSticker — новый стикер.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "user_id": user_id,
            "name": name,
            "sticker": serialize(sticker),
        }
        scalar = {
            "request_key": request_key,
            "launch_data": launch_data,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v
        return await self.call("addStickerToSet", **params)

    async def replace_sticker_in_set(
        self,
        user_id: int,
        name: str,
        old_sticker: str,
        sticker: Any,
        *,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Заменяет стикер набора другим.

        :param user_id: Номер человека.
        :param name: Короткое имя набора.
        :param old_sticker: file_id заменяемого стикера.
        :param sticker: InputSticker — новый стикер.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "user_id": user_id,
            "name": name,
            "old_sticker": old_sticker,
            "sticker": serialize(sticker),
        }
        scalar = {
            "request_key": request_key,
            "launch_data": launch_data,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v
        return await self.call("replaceStickerInSet", **params)

    async def delete_sticker_from_set(
        self,
        sticker: str,
        *,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Убирает стикер из набора.

        Набор находится по file_id стикера.

        :param sticker: file_id стикера.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"sticker": sticker}
        if request_key is not None:
            params["request_key"] = request_key
        if launch_data is not None:
            params["launch_data"] = launch_data
        return await self.call("deleteStickerFromSet", **params)

    async def set_sticker_position_in_set(
        self,
        sticker: str,
        position: int,
        *,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Переставляет стикер в наборе.

        :param sticker: file_id стикера.
        :param position: Новое место, с 0.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "sticker": sticker,
            "position": position,
        }
        if request_key is not None:
            params["request_key"] = request_key
        if launch_data is not None:
            params["launch_data"] = launch_data
        return await self.call("setStickerPositionInSet", **params)

    async def set_sticker_emoji_list(
        self,
        sticker: str,
        emoji_list: list[str],
        *,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Меняет эмодзи стикера.

        :param sticker: file_id стикера.
        :param emoji_list: От 1 до 20 эмодзи.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "sticker": sticker,
            "emoji_list": serialize(emoji_list),
        }
        if request_key is not None:
            params["request_key"] = request_key
        if launch_data is not None:
            params["launch_data"] = launch_data
        return await self.call("setStickerEmojiList", **params)

    async def set_sticker_set_thumbnail(
        self,
        user_id: int,
        name: str,
        *,
        thumbnail: Optional[str] = None,
        format: Optional[str] = None,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Задаёт обложку набора или снимает её.

        Без thumbnail обложка набора снимается.

        :param user_id: Номер человека.
        :param name: Короткое имя набора.
        :param thumbnail: Файл, attach://<часть> или file_id.
        :param format: static, animated или video; нужен вместе
            с thumbnail.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "user_id": user_id,
            "name": name,
        }
        scalar = {
            "thumbnail": thumbnail,
            "format": format,
            "request_key": request_key,
            "launch_data": launch_data,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v
        return await self.call("setStickerSetThumbnail", **params)

    async def set_sticker_set_title(
        self,
        name: str,
        title: str,
        *,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Задаёт название набора стикеров.

        :param name: Короткое имя набора.
        :param title: Новое название.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "name": name,
            "title": title,
        }
        if request_key is not None:
            params["request_key"] = request_key
        if launch_data is not None:
            params["launch_data"] = launch_data
        return await self.call("setStickerSetTitle", **params)

    async def delete_sticker_set(
        self,
        name: str,
        *,
        request_key: Optional[str] = None,
        launch_data: Optional[str] = None,
    ) -> bool:
        """
        Удаляет набор.

        :param name: Короткое имя набора.
        :param request_key: 32 hex-цифры — идемпотентность при повторе.
        :param launch_data: Данные запуска страницы бота.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"name": name}
        if request_key is not None:
            params["request_key"] = request_key
        if launch_data is not None:
            params["launch_data"] = launch_data
        return await self.call("deleteStickerSet", **params)

    async def get_sticker_set(self, name: str) -> dict:
        """
        Набор стикеров по имени.

        file_id стикера из этого набора называет набор, поэтому методы,
        которые меняют стикер, находят набор по нему.

        :param name: Короткое имя набора.
        :return: Объект StickerSet (raw dict).
        """
        return await self.call("getStickerSet", name=name)

    async def get_custom_emoji_stickers(
        self,
        custom_emoji_ids: list[str],
    ) -> list[dict]:
        """
        Стикеры эмодзи по их custom_emoji_id.

        Порядок — как в вызове; имя, которого шлюз не давал, или
        стикер, которого в наборе уже нет, пропускаются.

        :param custom_emoji_ids: До 200 custom_emoji_id.
        :return: Список Sticker (raw dict).
        """
        return await self.call(
            "getCustomEmojiStickers",
            custom_emoji_ids=serialize(custom_emoji_ids),
        ) 