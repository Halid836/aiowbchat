from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class WebAppData:
    """
    Данные, которые страница бота отправила боту.

    :param data: Данные.
    :param button_text: Текст кнопки, из которой открыта страница.
    """
    data: str
    button_text: str
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "WebAppData":
        return cls(
            data=d["data"],
            button_text=d["button_text"],
            raw=d,
        ) 