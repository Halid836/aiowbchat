from __future__ import annotations

from typing import Any

import aiohttp

from ..exceptions import BotAPIError


class FilesMixin:
    async def get_file(self, file_id: str) -> dict:
        """
        Называет путь файла для скачивания.

        Байты отдаёт GET /file/bot<token>/<file_path>;
        файл не больше 50 МиБ.

        :param file_id: Идентификатор файла из сообщения.
        :return: Объект File (с file_path).
        """
        return await self.call("getFile", file_id=file_id)

    async def download_file(self, file_path: str, destination: str | None = None) -> bytes:
        """
        Скачивает файл по пути из getFile.

        GET https://chat.wb.ru/v3/api/file/bot<token>/<file_path>

        :param file_path: file_path из ответа getFile.
        :param destination: Если задан — сохранить в файл, иначе вернуть bytes.
        :return: Байты файла (если destination не задан).
        """
        if self._session is None:
            self._session = aiohttp.ClientSession()
        url = f"{self.BASE_URL}/file/bot{self.token}/{file_path}"
        timeout = aiohttp.ClientTimeout(total=self.timeout)
        async with self._session.get(url, timeout=timeout) as resp:
            if resp.status != 200:
                raise BotAPIError(resp.status, f"file download failed: {resp.reason}")
            body = await resp.read()
        if destination is not None:
            with open(destination, "wb") as f:
                f.write(body)
            return b""
        return body 