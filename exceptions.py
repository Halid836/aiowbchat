from __future__ import annotations

from typing import Optional


class BotAPIError(Exception):
    """Ошибка, которую вернул сервис (поле failure)."""

    def __init__(
        self,
        error_code: int,
        description: str,
        retry_after: Optional[int] = None,
    ) -> None:
        self.error_code = error_code
        self.description = description
        self.retry_after = retry_after
        super().__init__(f"[{error_code}] {description}") 