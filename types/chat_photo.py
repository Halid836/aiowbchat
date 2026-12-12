from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ChatPhoto:
    """Фото чата: один файл в обоих размерах."""

    small_file_id: str
    small_file_unique_id: str
    big_file_id: str
    big_file_unique_id: str
    raw: dict = field(default_factory=dict, repr=False)

    @classmethod
    def from_dict(cls, d: dict) -> "ChatPhoto":
        return cls(
            small_file_id=d["small_file_id"],
            small_file_unique_id=d["small_file_unique_id"],
            big_file_id=d["big_file_id"],
            big_file_unique_id=d["big_file_unique_id"],
            raw=d,
        ) 