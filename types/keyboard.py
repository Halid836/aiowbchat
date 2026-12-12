from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class WebAppInfo:
    url: str

    def to_dict(self) -> dict:
        return {"url": self.url}


@dataclass
class LoginUrl:
    url: str
    forward_text: Optional[str] = None
    bot_username: Optional[str] = None
    request_write_access: Optional[bool] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"url": self.url}
        if self.forward_text is not None:
            d["forward_text"] = self.forward_text
        if self.bot_username is not None:
            d["bot_username"] = self.bot_username
        if self.request_write_access is not None:
            d["request_write_access"] = self.request_write_access
        return d


@dataclass
class CopyTextButton:
    text: str

    def to_dict(self) -> dict:
        return {"text": self.text}


@dataclass
class CallbackGame:
    """Пустой объект — кнопка запускает игру сообщения."""

    def to_dict(self) -> dict:
        return {}


@dataclass
class InlineKeyboardButton:
    text: str
    url: Optional[str] = None
    callback_data: Optional[str] = None
    web_app: Optional[WebAppInfo] = None
    login_url: Optional[LoginUrl] = None
    switch_inline_query: Optional[str] = None
    switch_inline_query_current_chat: Optional[str] = None
    switch_inline_query_chosen_chat: Optional[dict] = None
    copy_text: Optional[CopyTextButton] = None
    callback_game: Optional[CallbackGame] = None
    pay: Optional[bool] = None
    disabled: Optional[bool] = None
    style: Optional[str] = None
    icon_custom_emoji_id: Optional[str] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"text": self.text}
        if self.url is not None:
            d["url"] = self.url
        if self.callback_data is not None:
            d["callback_data"] = self.callback_data
        if self.web_app is not None:
            d["web_app"] = self.web_app.to_dict()
        if self.login_url is not None:
            d["login_url"] = self.login_url.to_dict()
        if self.switch_inline_query is not None:
            d["switch_inline_query"] = self.switch_inline_query
        if self.switch_inline_query_current_chat is not None:
            d["switch_inline_query_current_chat"] = self.switch_inline_query_current_chat
        if self.switch_inline_query_chosen_chat is not None:
            d["switch_inline_query_chosen_chat"] = self.switch_inline_query_chosen_chat
        if self.copy_text is not None:
            d["copy_text"] = self.copy_text.to_dict()
        if self.callback_game is not None:
            d["callback_game"] = self.callback_game.to_dict()
        if self.pay is not None:
            d["pay"] = self.pay
        if self.disabled is not None:
            d["disabled"] = self.disabled
        if self.style is not None:
            d["style"] = self.style
        if self.icon_custom_emoji_id is not None:
            d["icon_custom_emoji_id"] = self.icon_custom_emoji_id
        return d


@dataclass
class InlineKeyboardMarkup:
    inline_keyboard: list[list[InlineKeyboardButton]] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "inline_keyboard": [
                [btn.to_dict() for btn in row] for row in self.inline_keyboard
            ]
        }


@dataclass
class KeyboardButtonRequestUsers:
    request_id: int
    user_is_bot: Optional[bool] = None
    user_is_premium: Optional[bool] = None
    max_quantity: Optional[int] = None
    request_name: Optional[bool] = None
    request_username: Optional[bool] = None
    request_photo: Optional[bool] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"request_id": self.request_id}
        for k in (
            "user_is_bot", "user_is_premium", "max_quantity",
            "request_name", "request_username", "request_photo",
        ):
            v = getattr(self, k)
            if v is not None:
                d[k] = v
        return d


@dataclass
class KeyboardButtonRequestChat:
    request_id: int
    chat_is_channel: bool
    chat_is_forum: Optional[bool] = None
    chat_has_username: Optional[bool] = None
    chat_is_created: Optional[bool] = None
    user_administrator_rights: Optional[dict] = None
    bot_administrator_rights: Optional[dict] = None
    bot_is_member: Optional[bool] = None
    request_title: Optional[bool] = None
    request_username: Optional[bool] = None
    request_photo: Optional[bool] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {
            "request_id": self.request_id,
            "chat_is_channel": self.chat_is_channel,
        }
        for k in (
            "chat_is_forum", "chat_has_username", "chat_is_created",
            "user_administrator_rights", "bot_administrator_rights",
            "bot_is_member", "request_title", "request_username", "request_photo",
        ):
            v = getattr(self, k)
            if v is not None:
                d[k] = v
        return d


@dataclass
class KeyboardButton:
    text: str
    request_contact: Optional[bool] = None
    request_location: Optional[bool] = None
    request_poll: Optional[dict] = None
    web_app: Optional[WebAppInfo] = None
    request_users: Optional[KeyboardButtonRequestUsers] = None
    request_chat: Optional[KeyboardButtonRequestChat] = None
    style: Optional[str] = None
    icon_custom_emoji_id: Optional[str] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"text": self.text}
        if self.request_contact is not None:
            d["request_contact"] = self.request_contact
        if self.request_location is not None:
            d["request_location"] = self.request_location
        if self.request_poll is not None:
            d["request_poll"] = self.request_poll
        if self.web_app is not None:
            d["web_app"] = self.web_app.to_dict()
        if self.request_users is not None:
            d["request_users"] = self.request_users.to_dict()
        if self.request_chat is not None:
            d["request_chat"] = self.request_chat.to_dict()
        if self.style is not None:
            d["style"] = self.style
        if self.icon_custom_emoji_id is not None:
            d["icon_custom_emoji_id"] = self.icon_custom_emoji_id
        return d


@dataclass
class KeyboardButtonPollType:
    type: Optional[str] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {}
        if self.type is not None:
            d["type"] = self.type
        return d


@dataclass
class ReplyKeyboardMarkup:
    keyboard: list[list[KeyboardButton]] = field(default_factory=list)
    resize_keyboard: Optional[bool] = None
    one_time_keyboard: Optional[bool] = None
    is_persistent: Optional[bool] = None
    input_field_placeholder: Optional[str] = None
    selective: Optional[bool] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {
            "keyboard": [[btn.to_dict() for btn in row] for row in self.keyboard],
        }
        if self.resize_keyboard is not None:
            d["resize_keyboard"] = self.resize_keyboard
        if self.one_time_keyboard is not None:
            d["one_time_keyboard"] = self.one_time_keyboard
        if self.is_persistent is not None:
            d["is_persistent"] = self.is_persistent
        if self.input_field_placeholder is not None:
            d["input_field_placeholder"] = self.input_field_placeholder
        if self.selective is not None:
            d["selective"] = self.selective
        return d


@dataclass
class ReplyKeyboardRemove:
    remove_keyboard: bool = True
    selective: Optional[bool] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"remove_keyboard": self.remove_keyboard}
        if self.selective is not None:
            d["selective"] = self.selective
        return d


@dataclass
class ForceReply:
    force_reply: bool = True
    input_field_placeholder: Optional[str] = None
    selective: Optional[bool] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"force_reply": self.force_reply}
        if self.input_field_placeholder is not None:
            d["input_field_placeholder"] = self.input_field_placeholder
        if self.selective is not None:
            d["selective"] = self.selective
        return d 