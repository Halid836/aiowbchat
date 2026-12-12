from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class BotProfileMixin:
    async def get_me(self) -> dict:
        """
        Кто бот.

        Кроме полей пользователя отвечает правилами бота и ключом
        страниц, если сервис их подписывает.

        :return: Объект BotUser (raw dict).
        """
        return await self.call("getMe")

    async def set_my_commands(
        self,
        commands: list,
        *,
        scope: Optional[Any] = None,
        language_code: Optional[str] = None,
    ) -> bool:
        """
        Задаёт список команд бота.

        :param commands: Список BotCommand; пустой список убирает их.
        :param scope: BotCommandScope — для кого; по умолчанию для всех.
        :param language_code: Язык (код IETF): команды для тех, у кого он;
            без него — для всех остальных.
        :return: True при успехе.
        """
        serialized_commands = [
            c.to_dict() if hasattr(c, "to_dict") else c for c in commands
        ]

        params: dict[str, Any] = {
            "commands": serialize(serialized_commands),
        }

        if scope is not None:
            params["scope"] = serialize(scope)
        if language_code is not None:
            params["language_code"] = language_code

        return await self.call("setMyCommands", **params)

    async def delete_my_commands(
        self,
        *,
        scope: Optional[Any] = None,
        language_code: Optional[str] = None,
    ) -> bool:
        """
        Убирает команды бота.

        :param scope: BotCommandScope — для кого; по умолчанию для всех.
        :param language_code: Язык (код IETF): команды для тех, у кого он;
            без него — для всех остальных.
        :return: True при успехе.
        """
        params: dict[str, Any] = {}
        if scope is not None:
            params["scope"] = serialize(scope)
        if language_code is not None:
            params["language_code"] = language_code
        return await self.call("deleteMyCommands", **params)

    async def get_my_commands(
        self,
        *,
        scope: Optional[Any] = None,
        language_code: Optional[str] = None,
    ) -> list[dict]:
        """
        Команды бота так, как их держит сервис.

        :param scope: BotCommandScope — для кого; по умолчанию для всех.
        :param language_code: Язык (код IETF): команды для тех, у кого он;
            без него — для всех остальных.
        :return: Список BotCommand (raw dict).
        """
        params: dict[str, Any] = {}
        if scope is not None:
            params["scope"] = serialize(scope)
        if language_code is not None:
            params["language_code"] = language_code
        return await self.call("getMyCommands", **params)

    async def set_chat_menu_button(
        self,
        *,
        menu_button: Optional[Any] = None,
        chat_id: Optional[int] = None,
    ) -> bool:
        """
        Задаёт кнопку меню бота: список команд или страница —
        во всех личных чатах или в одном.

        Без chat_id — кнопка всех личных чатов бота; default и commands
        здесь — список команд. С chat_id — кнопка одного личного чата:
        default возвращает ему кнопку всех чатов. Человек видит новую
        кнопку одного чата сразу. Чат не личный — 400; чат, где бота
        нет, — 400 «chat not found».

        :param menu_button: MenuButton — кнопка; без неё — default.
        :param chat_id: Личный чат, кнопку которого задать; без него —
            кнопка всех личных чатов.
        :return: True при успехе.
        """
        params: dict[str, Any] = {}
        if menu_button is not None:
            params["menu_button"] = serialize(menu_button)
        if chat_id is not None:
            params["chat_id"] = chat_id
        return await self.call("setChatMenuButton", **params)

    async def get_chat_menu_button(
        self,
        *,
        chat_id: Optional[int] = None,
    ) -> dict:
        """
        Кнопка меню бота: во всех личных чатах или в одном.

        Без chat_id — web_app или commands; с chat_id — кнопка этого
        чата, или default, если своей у него нет.

        :param chat_id: Личный чат; без него — кнопка всех личных чатов.
        :return: Объект MenuButton (raw dict).
        """
        params: dict[str, Any] = {}
        if chat_id is not None:
            params["chat_id"] = chat_id
        return await self.call("getChatMenuButton", **params)

    async def set_my_settings(
        self,
        *,
        supports_inline_queries: Optional[bool] = None,
        inline_query_placeholder: Optional[str] = None,
        inline_feedback: Optional[bool] = None,
        main_web_app_url: Optional[str] = None,
        main_web_app_in_attachment_menu: Optional[bool] = None,
    ) -> bool:
        """
        Настройки бота, которые у Telegram задаёт BotFather:
        inline-режим и главная страница.

        Inline-режим включается тремя параметрами сразу —
        supports_inline_queries, inline_query_placeholder и inline_feedback,
        выключается одним supports_inline_queries: false; главная страница
        задаётся main_web_app_url вместе с main_web_app_in_attachment_menu,
        убирается одним пустым main_web_app_url. Названа только часть — 400.

        :param supports_inline_queries: Включить или выключить inline-режим.
        :param inline_query_placeholder: Подсказка в поле ввода, до 64 знаков;
            нужна, чтобы включить режим.
        :param inline_feedback: Присылать chosen_inline_result;
            нужен, чтобы включить режим.
        :param main_web_app_url: Адрес https главной страницы;
            пустой убирает её.
        :param main_web_app_in_attachment_menu: Предлагать главную страницу
            в меню вложений; нужен вместе с непустым main_web_app_url.
        :return: True при успехе.
        """
        params: dict[str, Any] = {}
        scalar = {
            "supports_inline_queries": supports_inline_queries,
            "inline_query_placeholder": inline_query_placeholder,
            "inline_feedback": inline_feedback,
            "main_web_app_url": main_web_app_url,
            "main_web_app_in_attachment_menu": main_web_app_in_attachment_menu,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v
        return await self.call("setMySettings", **params)

    async def set_my_web_app(
        self,
        short_name: str,
        *,
        url: Optional[str] = None,
    ) -> bool:
        """
        Задаёт страницу бота с коротким именем: ссылка /<бот>/<имя>
        открывает её, как главную.

        У Telegram такие страницы заводит BotFather (/newapp). Имя
        приводится к нижнему регистру, как ссылки; страниц с именем
        у бота не больше 20, ещё одна — 400. Пустой или пропущенный url
        убирает страницу. Ссылка передаёт странице startapp и mode
        (compact, fullscreen), как ссылка главной страницы.

        :param short_name: Имя: от 3 до 30 знаков a-z, 0-9 и _,
            с буквы.
        :param url: Адрес https страницы; пустой убирает её.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "short_name": short_name,
        }
        if url is not None:
            params["url"] = url
        return await self.call("setMyWebApp", **params)

    async def set_my_game(
        self,
        short_name: str,
        *,
        url: Optional[str] = None,
        title: Optional[str] = None,
        description: Optional[str] = None,
        photo: Optional[str] = None,
    ) -> bool:
        """
        Заводит игру бота с коротким именем или убирает её.

        Игра — страница бота с карточкой: sendGame отправляет её
        по имени, кнопка callback_game открывает url. Имя приводится
        к нижнему регистру; игр у бота не больше 20, ещё одна — 400.
        Пустой или пропущенный url убирает игру; отправленные сообщения
        остаются, но страница по ним больше не открывается.

        :param short_name: Имя: от 3 до 30 знаков a-z, 0-9 и _,
            с буквы.
        :param url: Адрес https страницы игры; пустой убирает игру.
        :param title: Название, от 1 до 64 знаков; нужно, чтобы
            завести игру.
        :param description: Описание, до 255 знаков.
        :param photo: Фото карточки: часть запроса, attach://<часть>,
            file_id или адрес http(s); нужно, чтобы завести игру.
        :return: True при успехе.
        """
        params: dict[str, Any] = {
            "short_name": short_name,
        }

        scalar = {
            "url": url,
            "title": title,
            "description": description,
            "photo": photo,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        return await self.call("setMyGame", **params)

    async def set_my_name(
        self,
        name: str,
        *,
        language_code: Optional[str] = None,
    ) -> bool:
        """
        Задаёт имя бота.

        :param name: Имя, от 1 до 64 знаков.
        :param language_code: Язык (код IETF): поле профиля для тех,
            у кого он; пустое значение поля убирает его для этого языка.
            Без языка — профиль для всех остальных.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"name": name}
        if language_code is not None:
            params["language_code"] = language_code
        return await self.call("setMyName", **params)

    async def set_my_description(
        self,
        description: str,
        *,
        language_code: Optional[str] = None,
    ) -> bool:
        """
        Задаёт описание бота.

        Остальные поля профиля остаются как есть; описание, которого
        нет в вызове, становится пустым.

        :param description: Описание.
        :param language_code: Язык (код IETF): поле профиля для тех,
            у кого он; пустое значение поля убирает его для этого языка.
            Без языка — профиль для всех остальных.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"description": description}
        if language_code is not None:
            params["language_code"] = language_code
        return await self.call("setMyDescription", **params)

    async def set_my_short_description(
        self,
        short_description: str,
        *,
        language_code: Optional[str] = None,
    ) -> bool:
        """
        Задаёт короткое описание бота.

        :param short_description: Короткое описание.
        :param language_code: Язык (код IETF): поле профиля для тех,
            у кого он; пустое значение поля убирает его для этого языка.
            Без языка — профиль для всех остальных.
        :return: True при успехе.
        """
        params: dict[str, Any] = {"short_description": short_description}
        if language_code is not None:
            params["language_code"] = language_code
        return await self.call("setMyShortDescription", **params)

    async def get_my_name(
        self,
        *,
        language_code: Optional[str] = None,
    ) -> dict:
        """
        Имя бота.

        :param language_code: Язык (код IETF): поле, заданное для него,
            пустое, если не задано. Без языка — профиль для всех остальных.
        :return: Объект MyName (raw dict).
        """
        params: dict[str, Any] = {}
        if language_code is not None:
            params["language_code"] = language_code
        return await self.call("getMyName", **params)

    async def get_my_description(
        self,
        *,
        language_code: Optional[str] = None,
    ) -> dict:
        """
        Описание бота.

        :param language_code: Язык (код IETF): поле, заданное для него,
            пустое, если не задано. Без языка — профиль для всех остальных.
        :return: Объект MyDescription (raw dict).
        """
        params: dict[str, Any] = {}
        if language_code is not None:
            params["language_code"] = language_code
        return await self.call("getMyDescription", **params)

    async def get_my_short_description(
        self,
        *,
        language_code: Optional[str] = None,
    ) -> dict:
        """
        Короткое описание бота.

        :param language_code: Язык (код IETF): поле, заданное для него,
            пустое, если не задано. Без языка — профиль для всех остальных.
        :return: Объект MyShortDescription (raw dict).
        """
        params: dict[str, Any] = {}
        if language_code is not None:
            params["language_code"] = language_code
        return await self.call("getMyShortDescription", **params)

    async def set_my_profile_photo(
        self,
        photo: Any,
    ) -> bool:
        """
        Задаёт свою картинку бота.

        Картинка проверяется и хранится как картинка профиля человека:
        те же размеры, история и уменьшенные копии.

        :param photo: InputProfilePhoto — картинка: static с photo.
        :return: True при успехе.
        """
        return await self.call("setMyProfilePhoto", photo=serialize(photo))

    async def remove_my_profile_photo(self) -> bool:
        """
        Убирает картинку бота.

        :return: True при успехе.
        """
        return await self.call("removeMyProfilePhoto")

    async def set_my_default_administrator_rights(
        self,
        *,
        rights: Optional[Any] = None,
        for_channels: Optional[bool] = None,
    ) -> bool:
        """
        Права, о которых бот просит, когда его делают администратором.

        :param rights: ChatAdministratorRights — права; без них бот
            ни о чём не просит.
        :param for_channels: Для каналов; без него — для групп.
        :return: True при успехе.
        """
        params: dict[str, Any] = {}
        if rights is not None:
            params["rights"] = serialize(rights)
        if for_channels is not None:
            params["for_channels"] = for_channels
        return await self.call("setMyDefaultAdministratorRights", **params)

    async def get_my_default_administrator_rights(
        self,
        *,
        for_channels: Optional[bool] = None,
    ) -> dict:
        """
        Права, о которых бот просит.

        :param for_channels: Для каналов; без него — для групп.
        :return: Объект ChatAdministratorRights (raw dict).
        """
        params: dict[str, Any] = {}
        if for_channels is not None:
            params["for_channels"] = for_channels
        return await self.call("getMyDefaultAdministratorRights", **params)

    async def get_calls_access(self) -> dict:
        """
        Вход бота в сервер звонков: токен, срок и адрес.

        С этим токеном программа бота запускает calls-bot pipe и
        принимает звонки. Пока правило бота «принимает звонки»
        выключено, метод отвечает 403.

        :return: Объект CallsAccess (raw dict).
        """
        return await self.call("getCallsAccess")

    async def set_my_calls(
        self,
        *,
        enabled: Optional[bool] = None,
    ) -> bool:
        """
        Бот сам включает или выключает правило «принимает звонки».

        Владелец делает то же в @robot. Состояние видно в поле
        can_take_calls ответа getMe.

        :param enabled: true — принимать звонки, false или не задан — нет.
        :return: True при успехе.
        """
        params: dict[str, Any] = {}
        if enabled is not None:
            params["enabled"] = enabled
        return await self.call("setMyCalls", **params) 