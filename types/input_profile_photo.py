from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class InputProfilePhoto:
    """
    Своя картинка бота.

    Поддерживается только static: движущаяся картинка — возможность
    Premium, у бота её нет.

    :param photo: attach://<часть> или file_id фотографии.
    :param type: "static".
    """
    photo: str
    type: str = "static"

    def to_dict(self) -> dict:
        return {"type": self.type, "photo": self.photo} 