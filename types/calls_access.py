from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class CallsAccess:
    """
    Вход бота в сервер звонков.

    :param token: Токен для calls-bot pipe.
    :param expires: Когда токен перестаёт действовать, unix-секунды.
    :param server: Адрес сервера звонков.
    """
    token: str
    expires: int
    server: str
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "CallsAccess":
        return cls(
            token=d["token"],
            expires=d["expires"],
            server=d["server"],
            raw=d,
        ) 