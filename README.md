# aiowbchat

**Асинхронная Python-библиотека** для API ботов [chat.wb.ru](https://chat.wb.ru) (WB Chat).

API и стиль кода максимально близки к **aiogram 3**: `Bot`, `Dispatcher`, `Router`, фильтры, хендлеры.

> **Версия 0.1.0 (Alpha)**  
> Библиотека — клиентская обёртка над HTTP API. Перед продакшеном проверяйте актуальность методов сервиса `chat.wb.ru`.

---

## Возможности

- Асинхронный клиент на `aiohttp`
- Полный набор методов API (сообщения, медиа, опросы, реакции, стикеры, inline, callback, чаты, форумы, webhook и др.)
- `Dispatcher` + `Router` (как в aiogram)
- Фильтры: `Command`, `Text`, `Dice`, `Game`, `Checklist`, кастомный `F`
- Типы: `Message`, `Chat`, `User`, `CallbackQuery`, `InlineQuery`, клавиатуры и др.
- Контекстный менеджер `async with Bot(...)`
- Поддержка long polling (`get_updates`) и webhook

---

## Установка

```bash
pip install aiowbchat
```

Требования:
- **Python 3.10+**
- `aiohttp >= 3.9`

Из исходников:

```bash
git clone https://github.com/Halid836/aiowbchat.git
cd aiowbchat
pip install -e .
```

---

## Быстрый старт

### 1. Простой вызов API

```python
import asyncio
from aiowbchat import Bot

async def main():
    async with Bot("YOUR_BOT_TOKEN") as bot:
        me = await bot.get_me()
        print(me)

        await bot.send_message(
            chat_id=123456789,
            text="Привет из aiowbchat!",
        )

asyncio.run(main())
```

### 2. Бот с диспетчером (polling)

```python
import asyncio
from aiowbchat import Bot, Dispatcher, Router, Command, Text

bot = Bot("YOUR_BOT_TOKEN")
dp = Dispatcher(bot)
router = Router()
dp.include_router(router)


@router.message(Command("start"))
async def cmd_start(message):
    await bot.send_message(
        chat_id=message.chat.id,
        text="Привет! Я бот на <b>aiowbchat</b> 👋",
        parse_mode="HTML",
    )


@router.message(Text(equals="пинг"))
async def ping(message):
    await bot.send_message(chat_id=message.chat.id, text="понг")


@router.message()
async def echo(message):
    if message.text:
        await bot.send_message(
            chat_id=message.chat.id,
            text=f"Вы написали: {message.text}",
        )


offset = 0

async def get_updates():
    global offset
    updates = await bot.get_updates(offset=offset, timeout=30, limit=100)
    if updates:
        offset = max(u["update_id"] for u in updates) + 1
    return updates


async def main():
    async with bot:
        await dp.start_polling(get_updates, poll_interval=0.5)


if __name__ == "__main__":
    asyncio.run(main())
```

---

## Основные компоненты

### `Bot`

Асинхронный клиент HTTP API.

```python
bot = Bot(
    token="...",           # токен бота
    session=None,          # своя aiohttp.ClientSession (опционально)
    timeout=30.0,          # таймаут запросов
)

async with bot:            # создаёт/закрывает сессию автоматически
    ...
await bot.close()          # или закрыть вручную
```

- **Базовый URL:** `https://chat.wb.ru/v3/api`
- Низкоуровневый вызов любого метода:

```python
result = await bot.call("getMe")
result = await bot.call("sendMessage", chat_id=123, text="hi")
```

### `Dispatcher`

Раздаёт входящие обновления роутерам.

```python
dp = Dispatcher(bot)
dp.include_router(router)

# Один update
await dp.feed_update(update_dict)

# Бесконечный polling-цикл
await dp.start_polling(get_updates, poll_interval=1.0)
```

Поддерживаемые типы обновлений:

| Поле update | Обработка |
|-------------|-----------|
| `message` | `@router.message(...)` |
| `callback_query` | `@router.callback_query(...)` |
| `inline_query` | `@router.inline_query(...)` |
| `stopped_message_generation` | `@router.stopped_generation()` |

### `Router`

Регистрация хендлеров по фильтрам.

```python
router = Router(name="main")

@router.message(Command("help"))
async def help_handler(message):
    ...

@router.callback_query()          # все callback
async def any_callback(cb):
    ...

@router.inline_query()
async def on_inline(iq):
    ...

@router.stopped_generation()
async def on_stopped(data: dict):
    ...
```

### Фильтры

| Фильтр | Описание | Пример |
|--------|----------|--------|
| `Command("start", "help")` | Команды с префиксом `/` | `@router.message(Command("start"))` |
| `Text(equals=...)` | Точное совпадение текста | `Text(equals="да")` |
| `Text(contains=...)` | Подстрока | `Text(contains="помощь")` |
| `Dice(emoji="🎲")` | Сообщение с dice | `Dice()` / `Dice(emoji="🎯")` |
| `Game(short_name=...)` | Игровое сообщение | `Game()` |
| `Checklist()` | Чеклист | `Checklist()` |
| `F(lambda m: ...)` | Произвольный предикат | `F(lambda m: m.text and m.text.isdigit())` |

Несколько фильтров работают как **AND**:

```python
@router.message(Command("ban"), F(lambda m: m.from_user and m.from_user.id == ADMIN_ID))
async def ban(...):
    ...
```

### Callback-фильтры

```python
from aiowbchat.router import CallbackData

@router.callback_query(CallbackData(equals="confirm"))
async def confirm(cb):
    await bot.answer_callback_query(cb.id, text="Подтверждено")

@router.callback_query(CallbackData(startswith="item:"))
async def item(cb):
    item_id = cb.data.split(":", 1)[1]
    ...
```

---

## Методы Bot (обзор)

Все методы вызываются как `await bot.method_name(...)`.

### Сообщения
- `send_message` — текст
- `send_message_draft` — черновик
- `forward_message` / `forward_messages`
- `copy_message` / `copy_messages`
- `edit_message_text` / `edit_message_caption` / `edit_message_media` / `edit_message_reply_markup`
- `delete_message` / `delete_messages`
- `delete_ephemeral_message` / `edit_ephemeral_message_text` / `edit_ephemeral_message_reply_markup`

### Медиа
- `send_photo`, `send_document`, `send_video`, `send_animation`
- `send_audio`, `send_voice`, `send_video_note`
- `send_media_group`
- `send_sticker`
- `get_file` / `download_file`

### Локации и контакты
- `send_location` / `edit_message_live_location` / `stop_message_live_location`
- `send_venue`
- `send_contact`

### Опросы, dice, игры, чеклисты
- `send_poll` / `stop_poll`
- `send_dice`
- `send_game` / `set_game_score` / `get_game_high_scores`
- `send_checklist` / `edit_message_checklist`

### Реакции
- `set_message_reaction`

### Callback / Inline / WebApp
- `answer_callback_query`
- `answer_inline_query`
- `answer_web_app_query`
- `answer_guest_query` / `answer_chat_join_request_query`

### Чаты и участники
- `get_chat` / `get_chat_member` / `get_chat_administrators`
- `ban_chat_member` / `unban_chat_member`
- `restrict_chat_member` / `promote_chat_member`
- `set_chat_permissions` / `set_chat_administrator_custom_title`
- `pin_chat_message` / `unpin_chat_message` / `unpin_all_chat_messages`
- `create_chat_invite_link` / `edit_chat_invite_link` / `revoke_chat_invite_link` / `export_chat_invite_link`
- `approve_chat_join_request` / `decline_chat_join_request`

### Форум (topics)
- `create_forum_topic` / `edit_forum_topic` / `close_forum_topic` / `reopen_forum_topic` / `delete_forum_topic`
- `edit_general_forum_topic` / `close_general_forum_topic` / `reopen_general_forum_topic`
- `hide_general_forum_topic` / `unhide_general_forum_topic`

### Профиль бота
- `get_me` / `log_out` / `close`
- `get_my_name` / `set_my_name`
- `get_my_description` / `set_my_description`
- `get_my_short_description` / `set_my_short_description`
- `set_my_profile_photo` / `remove_my_profile_photo`
- `get_my_commands` / `set_my_commands` / `delete_my_commands`
- `get_my_default_administrator_rights` / `set_my_default_administrator_rights`
- `get_chat_menu_button` / `set_chat_menu_button`
- `set_my_web_app` / `set_my_game` / `set_my_calls` / `set_my_settings`
- `get_calls_access`

### Стикеры
- `get_sticker_set` / `get_custom_emoji_stickers`
- `upload_sticker_file`
- `create_new_sticker_set` / `add_sticker_to_set` / `set_sticker_position_in_set`
- `delete_sticker_from_set` / `replace_sticker_in_set`
- `set_sticker_emoji_list` / `set_sticker_set_title` / `set_sticker_set_thumbnail`
- `delete_sticker_set`

### Обновления и webhook
- `get_updates` — long polling
- `set_webhook` / `delete_webhook` / `get_webhook_info`

### Прочее
- `send_chat_action` — «печатает…», «отправляет фото…» и т.д.

---

## Примеры методов

### Текст с разметкой

```python
await bot.send_message(
    chat_id=chat_id,
    text="Подтвердите действие:",
    parse_mode="HTML",
    protect_content=True,
    disable_notification=False,
)
```

### Фото

```python
await bot.send_photo(
    chat_id=chat_id,
    photo="https://example.com/image.jpg",   # или file_id / attach://
    caption="Подпись <b>с HTML</b>",
    parse_mode="HTML",
    has_spoiler=True,
)
```

### Long polling с offset

```python
offset = 0

async def get_updates():
    global offset
    updates = await bot.get_updates(offset=offset, timeout=30, limit=100)
    if updates:
        offset = max(u["update_id"] for u in updates) + 1
    return updates
```

### Webhook

```python
await bot.set_webhook(
    url="https://your.domain/webhook",
    secret_token="secret",
    drop_pending_updates=True,
    allowed_updates=["message", "callback_query"],
)

info = await bot.get_webhook_info()
print(info)

await bot.delete_webhook(drop_pending_updates=True)
```

---

## Типы

Основные типы доступны из корня пакета:

```python
from aiowbchat import Message, Chat, User, ReactionType, GameHighScore
```

Объекты создаются из словарей API:

```python
msg = Message.from_dict(raw)
msg._bot = bot          # привязка бота (делает Dispatcher автоматически)
```

Дополнительно в `aiowbchat.types`:
- `CallbackQuery`, `InlineQuery`
- `InlineKeyboardMarkup`, `InlineKeyboardButton`, `KeyboardButton`, …
- `Update`, `WebhookInfo`, `Sticker`, `BotCommand`, `ForumTopic`, `ChatMember` и др.

---

## Обработка ошибок

```python
from aiowbchat import BotAPIError
import asyncio

try:
    await bot.send_message(chat_id=1, text="hi")
except BotAPIError as e:
    print(e.error_code, e.description)
    if e.retry_after:                    # flood / rate limit
        await asyncio.sleep(e.retry_after)
```

---

## Структура пакета

```
aiowbchat/
├── __init__.py          # публичный API
├── client.py            # Bot + call()
├── dispatcher.py        # Dispatcher
├── router.py            # Router, CallbackData
├── filters.py           # Command, Text, Dice, Game, Checklist, F
├── exceptions.py        # BotAPIError
├── utils.py
├── methods/             # миксины методов API
│   ├── messages.py
│   ├── photos.py
│   ├── polls.py
│   ├── updates.py
│   └── ...
└── types/               # модели данных
    ├── message.py
    ├── chat.py
    ├── keyboard.py
    └── ...
```

---

## Рекомендации

1. **Токен** храните в переменных окружения (`os.getenv("BOT_TOKEN")`), не коммитьте.
2. Для продакшена предпочтительнее **webhook**, для разработки — long polling.
3. Методы API могут меняться — сверяйтесь с официальной документацией `chat.wb.ru`.
4. Библиотека в стадии Alpha: между минорными версиями возможны breaking changes.
5. `chat_id` — числовой id. `@username` **не принимается**.

---

## Разработка и публикация

```bash
# editable install
pip install -e .

# сборка
python -m build

# загрузка на PyPI
twine upload dist/*
```

---

## Ссылки

- Репозиторий: [github.com/Halid836/aiowbchat](https://github.com/Halid836/aiowbchat)
- Установка: `pip install aiowbchat`
- API: `https://chat.wb.ru/v3/api`

---

Сделано в стиле aiogram. Если чего-то не хватает — Issue или PR приветствуются. 
