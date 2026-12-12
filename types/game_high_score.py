from __future__ import annotations

from dataclasses import dataclass

from .user import User


@dataclass
class GameHighScore:
    """Место игрока на табло."""

    position: int
    user: User
    score: int

    @classmethod
    def from_dict(cls, d: dict) -> "GameHighScore":
        return cls(
            position=d["position"],
            user=User.from_dict(d["user"]),
            score=d["score"],
        ) 