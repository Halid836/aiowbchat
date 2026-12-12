from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class AcceptedGiftTypes:
    """
    Какие подарки чат принимает: подарков нет, все False.
    """
    unlimited_gifts: bool = False
    limited_gifts: bool = False
    unique_gifts: bool = False
    premium_subscription: bool = False
    gifts_from_channels: bool = False
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "AcceptedGiftTypes":
        return cls(
            unlimited_gifts=d.get("unlimited_gifts", False),
            limited_gifts=d.get("limited_gifts", False),
            unique_gifts=d.get("unique_gifts", False),
            premium_subscription=d.get("premium_subscription", False),
            gifts_from_channels=d.get("gifts_from_channels", False),
            raw=d,
        ) 