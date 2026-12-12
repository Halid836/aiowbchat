from __future__ import annotations

from typing import Any, Optional

from ..utils import serialize


class PollsMixin:
    async def send_poll(
        self,
        chat_id: int,
        question: str,
        options: list[dict],
        *,
        question_parse_mode: Optional[str] = None,
        question_entities: Optional[list[dict]] = None,
        is_anonymous: Optional[bool] = None,
        type: Optional[str] = None,
        allows_multiple_answers: Optional[bool] = None,
        correct_option_ids: Optional[list[int]] = None,
        explanation: Optional[str] = None,
        explanation_parse_mode: Optional[str] = None,
        explanation_entities: Optional[list[dict]] = None,
        explanation_media: Optional[dict] = None,
        open_period: Optional[int] = None,
        close_date: Optional[int] = None,
        description: Optional[str] = None,
        description_parse_mode: Optional[str] = None,
        description_entities: Optional[list[dict]] = None,
        media: Optional[dict] = None,
        allows_revoting: Optional[bool] = None,
        allow_adding_options: Optional[bool] = None,
        hide_results_until_closes: Optional[bool] = None,
        shuffle_options: Optional[bool] = None,
        members_only: Optional[bool] = None,
        country_codes: Optional[list[str]] = None,
        message_thread_id: Optional[int] = None,
        reply_parameters: Optional[dict] = None,
        reply_to_message_id: Optional[int] = None,
        reply_markup: Optional[dict] = None,
        protect_content: Optional[bool] = None,
        disable_notification: Optional[bool] = None,
    ) -> dict:
        """
        Отправляет опрос или викторину.

        is_anonymous по умолчанию истинно: опрос не называет голосовавших.
        Бот узнаёт о голосах из обновлений poll_answer (открытый опрос)
        и poll (счёт анонимного опроса не чаще раза в секунду и закрытие).
        Время закрытия — open_period или close_date.

        :param chat_id: Номер чата. @username не принимается.
        :param question: Вопрос.
        :param options: Список InputPollOption, от 1 до 10 по умолчанию.
        :param question_parse_mode: Разметка вопроса.
        :param question_entities: Выделения в вопросе.
        :param is_anonymous: Не называть голосовавших; по умолчанию да.
        :param type: regular или quiz.
        :param allows_multiple_answers: Можно выбрать несколько ответов.
        :param correct_option_ids: Верные ответы викторины (номера по возрастанию).
        :param explanation: Разбор викторины.
        :param explanation_parse_mode: Разметка разбора.
        :param explanation_entities: Выделения в разборе.
        :param explanation_media: Что показать с разбором.
        :param open_period: Сколько секунд опрос открыт (от 5 до ~30 дней).
        :param close_date: Когда закрыть, unix-секунды.
        :param description: Что сказано под вопросом, до 1024 знаков.
        :param description_parse_mode: Разметка описания.
        :param description_entities: Выделения в описании.
        :param media: Что показать с описанием.
        :param allows_revoting: Голос можно поменять и забрать; по умолчанию да.
            У викторины — только false.
        :param allow_adding_options: Голосующие добавляют ответы; не у викторины.
        :param hide_results_until_closes: Счёт видит только автор до закрытия.
        :param shuffle_options: Каждому читателю ответы в своём порядке.
        :param members_only: Голосуют только те, кто в канале больше суток.
        :param country_codes: Не поддерживается: непустой список — 400.
        :param message_thread_id: Номер темы форума.
        :param reply_parameters: Сообщение, на которое отвечают.
        :param reply_to_message_id: Короткая запись reply_parameters.message_id.
        :param reply_markup: Кнопки или клавиатура.
        :param protect_content: Запрет пересылки/копирования/сохранения.
        :param disable_notification: Без звука.
        :return: Объект Message (с poll).
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "question": question,
            "options": serialize(options),
        }

        scalar = {
            "question_parse_mode": question_parse_mode,
            "is_anonymous": is_anonymous,
            "type": type,
            "allows_multiple_answers": allows_multiple_answers,
            "explanation": explanation,
            "explanation_parse_mode": explanation_parse_mode,
            "open_period": open_period,
            "close_date": close_date,
            "description": description,
            "description_parse_mode": description_parse_mode,
            "allows_revoting": allows_revoting,
            "allow_adding_options": allow_adding_options,
            "hide_results_until_closes": hide_results_until_closes,
            "shuffle_options": shuffle_options,
            "members_only": members_only,
            "message_thread_id": message_thread_id,
            "reply_to_message_id": reply_to_message_id,
            "protect_content": protect_content,
            "disable_notification": disable_notification,
        }
        for k, v in scalar.items():
            if v is not None:
                params[k] = v

        complex_ = {
            "question_entities": question_entities,
            "correct_option_ids": correct_option_ids,
            "explanation_entities": explanation_entities,
            "explanation_media": explanation_media,
            "description_entities": description_entities,
            "media": media,
            "country_codes": country_codes,
            "reply_parameters": reply_parameters,
            "reply_markup": reply_markup,
        }
        for k, v in complex_.items():
            if v is not None:
                params[k] = serialize(v)

        return await self.call("sendPoll", **params)

    async def stop_poll(
        self,
        chat_id: int,
        message_id: int,
        *,
        reply_markup: Optional[dict] = None,
    ) -> dict:
        """
        Закрывает опрос бота.

        :param chat_id: Номер чата. @username не принимается.
        :param message_id: Номер сообщения с опросом.
        :param reply_markup: Новые кнопки (InlineKeyboardMarkup);
            без них прежние остаются.
        :return: Объект Poll.
        """
        params: dict[str, Any] = {
            "chat_id": chat_id,
            "message_id": message_id,
        }
        if reply_markup is not None:
            params["reply_markup"] = serialize(reply_markup)
        return await self.call("stopPoll", **params) 