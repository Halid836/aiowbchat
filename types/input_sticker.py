from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class InputSticker:
    """
    Стикер для набора.

    :param sticker: attach://<часть>, file_id или файл.
    :param format: static, animated или video.
    :param emoji_list: От 1 до 20 эмодзи.
    """
    sticker: str
    format: str
    emoji_list: list[str]

    def to_dict(self) -> dict:
        return {
            "sticker": self.sticker,
            "format": self.format,
            "emoji_list": self.emoji_list,
        } 