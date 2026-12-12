# aiowbchat

Асинхронная Python-библиотека для работы с API ботов `chat.wb.ru`.

> Версия 0.1.0. Перед использованием проверьте актуальность методов и типов API
> `chat.wb.ru`: библиотека предоставляет клиентскую обёртку и не гарантирует
> совместимость с изменениями сервиса.

## Установка

```bash
pip install aiowbchat
```

## Быстрый старт

```python
import asyncio
from aiowbchat import Bot

async def main():
    async with Bot("YOUR_BOT_TOKEN") as bot:
        # Пример низкоуровневого вызова API.
        # Подставьте имя метода и параметры из документации chat.wb.ru.
        result = await bot.call("getMe")
        print(result)

asyncio.run(main())
```

## Диспетчер и роутеры

В пакете также доступны `Dispatcher`, `Router` и фильтры. Их конкретное
использование зависит от формата обновлений и способа получения updates,
который поддерживает ваш бот.

```python
from aiowbchat import Bot, Dispatcher, Router, Command

bot = Bot("YOUR_BOT_TOKEN")
dp = Dispatcher(bot)
router = Router()

dp.include_router(router)
```

Для запуска polling передайте в `Dispatcher.start_polling()` асинхронную
функцию `get_updates`, возвращающую список обновлений.

## Зависимости

- Python 3.10+
- aiohttp 3.9+

## Разработка из исходников

```bash
python -m pip install -e .
```

## Лицензия

Лицензия пока не указана. Перед публичной публикацией добавьте файл лицензии
и укажите соответствующий SPDX-идентификатор в `pyproject.toml`, если вы
являетесь правообладателем и выбрали лицензию.
