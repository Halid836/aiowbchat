from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class WebhookInfo:
    """
    Состояние вебхука.

    :param url: Адрес бота; пусто, если вебхука нет.
    :param has_custom_certificate: Всегда False.
    :param pending_update_count: Сколько обновлений ждёт доставки.
    :param allowed_updates: Какие виды заданы; нет — по умолчанию.
    :param max_connections: Сколько доставок одновременно.
    :param last_error_date: Когда была последняя ошибка доставки.
    :param last_error_message: Какая.
    """
    url: str
    has_custom_certificate: bool
    pending_update_count: int
    allowed_updates: list[str] | None = None
    max_connections: int | None = None
    last_error_date: int | None = None
    last_error_message: str | None = None
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "WebhookInfo":
        return cls(
            url=d["url"],
            has_custom_certificate=d["has_custom_certificate"],
            pending_update_count=d["pending_update_count"],
            allowed_updates=d.get("allowed_updates"),
            max_connections=d.get("max_connections"),
            last_error_date=d.get("last_error_date"),
            last_error_message=d.get("last_error_message"),
            raw=d,
        ) 