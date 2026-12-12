from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .chat import Chat
from .user import User


@dataclass
class Message:
    """Сообщение. Ответ (reply_to_message) называет только номер сообщения: date в нём 0."""

    message_id: int
    date: int
    chat: Chat
    text: str | None = None
    caption: str | None = None
    from_user: User | None = None
    reply_markup: dict | None = None
    poll: dict | None = None
    location: dict | None = None
    dice: dict | None = None
    game: dict | None = None
    checklist: dict | None = None
    contact: dict | None = None
    venue: dict | None = None
    photo: list[dict] | None = None
    document: dict | None = None
    video: dict | None = None
    animation: dict | None = None
    audio: dict | None = None
    voice: dict | None = None
    video_note: dict | None = None
    sticker: dict | None = None
    # --- новые поля из спецификации ---
    ephemeral_message_id: int | None = None
    receiver_user: User | None = None
    reply_to_ephemeral_message_id: int | None = None
    replaced_message_id: int | None = None
    sender_chat: Chat | None = None
    is_automatic_forward: bool | None = None
    author_signature: str | None = None
    reply_to_message: "Message | None" = None
    edit_date: int | None = None
    media_group_id: str | None = None
    via_bot: User | None = None
    guest_bot_caller_user: User | None = None
    guest_query_id: str | None = None
    has_protected_content: bool | None = None
    message_thread_id: int | None = None
    is_topic_message: bool | None = None
    entities: list[dict] | None = None
    caption_entities: list[dict] | None = None
    has_media_spoiler: bool | None = None
    checklist_tasks_done: dict | None = None
    checklist_tasks_added: dict | None = None
    forward_origin: dict | None = None
    web_app_data: dict | None = None
    raw: dict = field(default_factory=dict, repr=False)
    _bot: object | None = field(default=None, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "Message":
        return cls(
            message_id=d["message_id"],
            date=d["date"],
            chat=Chat.from_dict(d["chat"]),
            text=d.get("text"),
            caption=d.get("caption"),
            from_user=User.from_dict(d["from"]) if d.get("from") else None,
            reply_markup=d.get("reply_markup"),
            poll=d.get("poll"),
            location=d.get("location"),
            dice=d.get("dice"),
            game=d.get("game"),
            checklist=d.get("checklist"),
            contact=d.get("contact"),
            venue=d.get("venue"),
            photo=d.get("photo"),
            document=d.get("document"),
            video=d.get("video"),
            animation=d.get("animation"),
            audio=d.get("audio"),
            voice=d.get("voice"),
            video_note=d.get("video_note"),
            sticker=d.get("sticker"),
            ephemeral_message_id=d.get("ephemeral_message_id"),
            receiver_user=User.from_dict(d["receiver_user"]) if d.get("receiver_user") else None,
            reply_to_ephemeral_message_id=d.get("reply_to_ephemeral_message_id"),
            replaced_message_id=d.get("replaced_message_id"),
            sender_chat=Chat.from_dict(d["sender_chat"]) if d.get("sender_chat") else None,
            is_automatic_forward=d.get("is_automatic_forward"),
            author_signature=d.get("author_signature"),
            reply_to_message=(
                Message.from_dict(d["reply_to_message"])
                if d.get("reply_to_message") else None
            ),
            edit_date=d.get("edit_date"),
            media_group_id=d.get("media_group_id"),
            via_bot=User.from_dict(d["via_bot"]) if d.get("via_bot") else None,
            guest_bot_caller_user=(
                User.from_dict(d["guest_bot_caller_user"])
                if d.get("guest_bot_caller_user") else None
            ),
            guest_query_id=d.get("guest_query_id"),
            has_protected_content=d.get("has_protected_content"),
            message_thread_id=d.get("message_thread_id"),
            is_topic_message=d.get("is_topic_message"),
            entities=d.get("entities"),
            caption_entities=d.get("caption_entities"),
            has_media_spoiler=d.get("has_media_spoiler"),
            checklist_tasks_done=d.get("checklist_tasks_done"),
            checklist_tasks_added=d.get("checklist_tasks_added"),
            forward_origin=d.get("forward_origin"),
            web_app_data=d.get("web_app_data"),
            raw=d,
        )

    def _require_bot(self):
        if self._bot is None:
            raise RuntimeError("Message не привязан к Bot")
        return self._bot

    async def answer(self, text: str, **kwargs) -> "Message":
        """Ответ на это сообщение — как msg.answer() в aiogram."""
        bot = self._require_bot()
        data = await bot.send_message(
            chat_id=self.chat.id, text=text,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_photo(self, photo: str, **kwargs) -> "Message":
        """Ответить на это сообщение фото — как msg.answer_photo()."""
        bot = self._require_bot()
        data = await bot.send_photo(
            chat_id=self.chat.id, photo=photo,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_document(self, document: str, **kwargs) -> "Message":
        """Ответить на это сообщение документом — как msg.answer_document()."""
        bot = self._require_bot()
        data = await bot.send_document(
            chat_id=self.chat.id, document=document,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_video(self, video: str, **kwargs) -> "Message":
        """Ответить на это сообщение видео — как msg.answer_video()."""
        bot = self._require_bot()
        data = await bot.send_video(
            chat_id=self.chat.id, video=video,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_animation(self, animation: str, **kwargs) -> "Message":
        """Ответить на это сообщение анимацией — как msg.answer_animation()."""
        bot = self._require_bot()
        data = await bot.send_animation(
            chat_id=self.chat.id, animation=animation,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_audio(self, audio: str, **kwargs) -> "Message":
        """Ответить на это сообщение музыкой — как msg.answer_audio()."""
        bot = self._require_bot()
        data = await bot.send_audio(
            chat_id=self.chat.id, audio=audio,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_voice(self, voice: str, **kwargs) -> "Message":
        """Ответить на это сообщение голосовым — как msg.answer_voice()."""
        bot = self._require_bot()
        data = await bot.send_voice(
            chat_id=self.chat.id, voice=voice,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_video_note(self, video_note: str, **kwargs) -> "Message":
        """Ответить на это сообщение круглым видео — как msg.answer_video_note()."""
        bot = self._require_bot()
        data = await bot.send_video_note(
            chat_id=self.chat.id, video_note=video_note,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_sticker(self, sticker: str, **kwargs) -> "Message":
        """Ответить на это сообщение стикером — как msg.answer_sticker()."""
        bot = self._require_bot()
        data = await bot.send_sticker(
            chat_id=self.chat.id, sticker=sticker,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def answer_media_group(self, media: list[dict], **kwargs) -> list["Message"]:
        """Ответить на это сообщение альбомом — как msg.answer_media_group()."""
        bot = self._require_bot()
        data = await bot.send_media_group(
            chat_id=self.chat.id, media=media,
            reply_to_message_id=self.message_id, **kwargs,
        )
        return [Message.from_dict(m) for m in data]

    async def edit_text(self, text: str, **kwargs) -> "Message":
        """Править текст этого сообщения — как msg.edit_text() в aiogram."""
        bot = self._require_bot()
        data = await bot.edit_message_text(
            text=text, chat_id=self.chat.id,
            message_id=self.message_id, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def edit_caption(self, caption: str, **kwargs) -> "Message":
        """Править подпись этого сообщения — как msg.edit_caption() в aiogram."""
        bot = self._require_bot()
        data = await bot.edit_message_caption(
            caption=caption, chat_id=self.chat.id,
            message_id=self.message_id, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def edit_media(self, media: dict, **kwargs) -> "Message":
        """Заменить файл в этом сообщении — как msg.edit_media() в aiogram."""
        bot = self._require_bot()
        data = await bot.edit_message_media(
            media=media, chat_id=self.chat.id,
            message_id=self.message_id, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def edit_reply_markup(self, reply_markup=None, *, remove_keyboard: bool = False, **kwargs) -> "Message":
        """Править или убрать кнопки этого сообщения — как msg.edit_reply_markup()."""
        bot = self._require_bot()
        data = await bot.edit_message_reply_markup(
            chat_id=self.chat.id, message_id=self.message_id,
            reply_markup=reply_markup, remove_keyboard=remove_keyboard, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def edit_live_location(self, latitude: float, longitude: float, **kwargs) -> "Message":
        """Обновить live-локацию этого сообщения — как msg.edit_live_location()."""
        bot = self._require_bot()
        data = await bot.edit_message_live_location(
            latitude=latitude, longitude=longitude,
            chat_id=self.chat.id, message_id=self.message_id, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def stop_live_location(self, **kwargs) -> "Message":
        """Остановить live-локацию этого сообщения — как msg.stop_live_location()."""
        bot = self._require_bot()
        data = await bot.stop_message_live_location(
            chat_id=self.chat.id, message_id=self.message_id, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def delete(self) -> bool:
        """Удалить это сообщение — как msg.delete() в aiogram."""
        bot = self._require_bot()
        return await bot.delete_message(chat_id=self.chat.id, message_id=self.message_id)

    async def forward(self, chat_id: int, **kwargs) -> "Message":
        """Переслать это сообщение — как msg.forward() в aiogram."""
        bot = self._require_bot()
        data = await bot.forward_message(
            chat_id=chat_id, from_chat_id=self.chat.id,
            message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def forward_many(self, chat_id: int, message_ids: list[int], **kwargs) -> list[dict]:
        """Переслать пачку сообщений из этого чата."""
        bot = self._require_bot()
        return await bot.forward_messages(
            chat_id=chat_id, from_chat_id=self.chat.id,
            message_ids=message_ids, **kwargs,
        )

    async def copy_to(self, chat_id: int, **kwargs) -> dict:
        """Скопировать это сообщение — как msg.copy_to() в aiogram."""
        bot = self._require_bot()
        return await bot.copy_message(
            chat_id=chat_id, from_chat_id=self.chat.id,
            message_id=self.message_id, **kwargs,
        )

    async def copy_many_to(self, chat_id: int, message_ids: list[int], **kwargs) -> list[dict]:
        """Скопировать пачку сообщений из этого чата."""
        bot = self._require_bot()
        return await bot.copy_messages(
            chat_id=chat_id, from_chat_id=self.chat.id,
            message_ids=message_ids, **kwargs,
        )

    async def reply_poll(self, question: str, options: list[dict], **kwargs) -> "Message":
        """Ответить на это сообщение опросом — как msg.reply_poll()."""
        bot = self._require_bot()
        data = await bot.send_poll(
            chat_id=self.chat.id, question=question, options=options,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def stop_poll(self, **kwargs) -> dict:
        """Закрыть опрос в этом сообщении — как msg.stop_poll()."""
        bot = self._require_bot()
        return await bot.stop_poll(
            chat_id=self.chat.id, message_id=self.message_id, **kwargs,
        )

    async def react(self, reaction: list[dict], **kwargs) -> bool:
        """Поставить реакции на это сообщение — как msg.react()."""
        bot = self._require_bot()
        return await bot.set_message_reaction(
            chat_id=self.chat.id, message_id=self.message_id,
            reaction=reaction, **kwargs,
        )

    async def reply_dice(self, emoji: str | None = None, **kwargs) -> "Message":
        """Ответить на это сообщение игрой — как msg.reply_dice()."""
        bot = self._require_bot()
        data = await bot.send_dice(
            chat_id=self.chat.id, emoji=emoji,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def reply_game(self, game_short_name: str, **kwargs) -> "Message":
        """Ответить на это сообщение игрой бота — как msg.reply_game()."""
        bot = self._require_bot()
        data = await bot.send_game(
            chat_id=self.chat.id, game_short_name=game_short_name,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def set_game_score(self, user_id: int, score: int, **kwargs) -> Any:
        """Задать очки игрока для этой игры — как msg.set_game_score()."""
        bot = self._require_bot()
        return await bot.set_game_score(
            user_id=user_id, score=score,
            chat_id=self.chat.id, message_id=self.message_id, **kwargs,
        )

    async def get_game_high_scores(self, user_id: int, **kwargs) -> list[dict]:
        """Получить очки вокруг игрока — как msg.get_game_high_scores()."""
        bot = self._require_bot()
        return await bot.get_game_high_scores(
            user_id=user_id, chat_id=self.chat.id,
            message_id=self.message_id, **kwargs,
        )

    async def reply_checklist(self, checklist: dict, **kwargs) -> "Message":
        """Ответить на это сообщение списком задач — как msg.reply_checklist()."""
        bot = self._require_bot()
        data = await bot.send_checklist(
            chat_id=self.chat.id, checklist=checklist,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def edit_checklist(self, checklist: dict, **kwargs) -> "Message":
        """Заменить список задач в этом сообщении — как msg.edit_checklist()."""
        bot = self._require_bot()
        data = await bot.edit_message_checklist(
            chat_id=self.chat.id, message_id=self.message_id,
            checklist=checklist, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def reply_contact(self, phone_number: str, first_name: str, **kwargs) -> "Message":
        """Ответить на это сообщение контактом — как msg.reply_contact()."""
        bot = self._require_bot()
        data = await bot.send_contact(
            chat_id=self.chat.id, phone_number=phone_number,
            first_name=first_name, reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def reply_venue(self, latitude: float, longitude: float, title: str, address: str, **kwargs) -> "Message":
        """Ответить на это сообщение местом с названием — как msg.reply_venue()."""
        bot = self._require_bot()
        data = await bot.send_venue(
            chat_id=self.chat.id, latitude=latitude, longitude=longitude,
            title=title, address=address,
            reply_to_message_id=self.message_id, **kwargs,
        )
        msg = Message.from_dict(data); msg._bot = bot; return msg

    async def edit_ephemeral_text(self, text: str, **kwargs) -> "Message":
        """Править текст эфемерного сообщения — как msg.edit_ephemeral_text()."""
        bot = self._require_bot()
        receiver = self.raw.get("receiver_user") or {}
        data = await bot.edit_ephemeral_message_text(
            chat_id=self.chat.id, receiver_user_id=receiver.get("id"),
            ephemeral_message_id=self.raw.get("ephemeral_message_id"),
            text=text, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def edit_ephemeral_reply_markup(self, reply_markup=None, **kwargs) -> "Message":
        """Править кнопки эфемерного сообщения — как msg.edit_ephemeral_reply_markup()."""
        bot = self._require_bot()
        receiver = self.raw.get("receiver_user") or {}
        data = await bot.edit_ephemeral_message_reply_markup(
            chat_id=self.chat.id, receiver_user_id=receiver.get("id"),
            ephemeral_message_id=self.raw.get("ephemeral_message_id"),
            reply_markup=reply_markup, **kwargs,
        )
        if isinstance(data, dict):
            msg = Message.from_dict(data); msg._bot = bot; return msg
        return data

    async def delete_ephemeral(self, **kwargs) -> bool:
        """Удалить эфемерное сообщение — как msg.delete_ephemeral()."""
        bot = self._require_bot()
        receiver = self.raw.get("receiver_user") or {}
        return await bot.delete_ephemeral_message(
            chat_id=self.chat.id, receiver_user_id=receiver.get("id"),
            ephemeral_message_id=self.raw.get("ephemeral_message_id"),
            **kwargs,
        ) 