from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class InputTextMessageContent:
    message_text: str
    parse_mode: Optional[str] = None
    entities: Optional[list[dict]] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"message_text": self.message_text}
        if self.parse_mode is not None:
            d["parse_mode"] = self.parse_mode
        if self.entities is not None:
            d["entities"] = self.entities
        return d


@dataclass
class InlineQueryResult:
    """
    Универсальный InlineQueryResult.

    type: article | photo | sticker | document | video | audio | voice | gif | mpeg4_gif | game
    """
    type: str
    id: str
    title: Optional[str] = None
    description: Optional[str] = None
    input_message_content: Optional[InputTextMessageContent] = None
    reply_markup: Optional[Any] = None
    caption: Optional[str] = None
    parse_mode: Optional[str] = None
    caption_entities: Optional[list[dict]] = None
    mime_type: Optional[str] = None
    photo_file_id: Optional[str] = None
    photo_url: Optional[str] = None
    sticker_file_id: Optional[str] = None
    game_short_name: Optional[str] = None
    mpeg4_file_id: Optional[str] = None
    mpeg4_url: Optional[str] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"type": self.type, "id": self.id}
        scalar = {
            "title": self.title,
            "description": self.description,
            "caption": self.caption,
            "parse_mode": self.parse_mode,
            "mime_type": self.mime_type,
            "photo_file_id": self.photo_file_id,
            "photo_url": self.photo_url,
            "sticker_file_id": self.sticker_file_id,
            "game_short_name": self.game_short_name,
            "mpeg4_file_id": self.mpeg4_file_id,
            "mpeg4_url": self.mpeg4_url,
        }
        for k, v in scalar.items():
            if v is not None:
                d[k] = v
        if self.input_message_content is not None:
            d["input_message_content"] = (
                self.input_message_content.to_dict()
                if hasattr(self.input_message_content, "to_dict")
                else self.input_message_content
            )
        if self.caption_entities is not None:
            d["caption_entities"] = self.caption_entities
        if self.reply_markup is not None:
            d["reply_markup"] = (
                self.reply_markup.to_dict()
                if hasattr(self.reply_markup, "to_dict")
                else self.reply_markup
            )
        return d


@dataclass
class InlineQueryResultsButton:
    text: str
    start_parameter: Optional[str] = None

    def to_dict(self) -> dict:
        d: dict[str, Any] = {"text": self.text}
        if self.start_parameter is not None:
            d["start_parameter"] = self.start_parameter
        return d 