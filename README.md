# lazygram

A lightweight, composition-based application layer around
[aiogram](https://github.com/aiogram/aiogram).

LazyGram keeps the repeated application bootstrap out of small Telegram bots while
leaving handlers, filters, middleware, FSM states, and Telegram API calls as normal
aiogram code.

## Requirements

- Python 3.12
- uv

## Installation

Until v2 is published, add the Git source to your project's `pyproject.toml`:

```toml
[project]
dependencies = [
    "lazygram",
]

[tool.uv.sources]
lazygram = { git = "https://github.com/eugene87222/lazygram.git", branch = "feat/lazygram-v2-composition" }
```

Then resolve and install it with:

```bash
uv lock
uv sync
```

After a stable v2 release is published to PyPI, the Git source override can be removed.

## Quick start

```python
import asyncio
import os

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from lazygram import LazyGram, configure_logging

router = Router()


@router.message(Command("start"))
async def cmd_start(message: Message) -> None:
    await message.answer("Hi!")


async def main() -> None:
    configure_logging()
    app = LazyGram(token=os.environ["BOT_TOKEN"])
    app.include_router(router)
    await app.run()


if __name__ == "__main__":
    asyncio.run(main())
```

By default, LazyGram configures the aiogram Bot with HTML parse mode, matching the
previous LazyGram 1.x default.

## Multiple routers

Keep features in their own modules and compose them at the application entrypoint:

```python
from lazygram import LazyGram

from routers.admin import router as admin_router
from routers.public import router as public_router

app = LazyGram(token=token)
app.include_routers(public_router, admin_router)
```

Router order is preserved. Register more specific handlers before catch-all handlers.

## Configuration and FSM storage

Pass aiogram's `DefaultBotProperties` through `LazyGramConfig`:

```python
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from lazygram import LazyGram, LazyGramConfig

config = LazyGramConfig(
    default_bot_properties=DefaultBotProperties(
        parse_mode=ParseMode.HTML,
        link_preview_is_disabled=True,
    )
)
app = LazyGram(token=token, config=config)
```

Pass an aiogram storage implementation when the bot needs explicit FSM storage. An optional custom aiogram HTTP session can also be injected with the `session` argument:

```python
from aiogram.fsm.storage.redis import RedisStorage

app = LazyGram(token=token, storage=RedisStorage.from_url(redis_url))
```

For example, pass a custom `AiohttpSession` when you need to configure the HTTP client:

```python
from aiogram.client.session.aiohttp import AiohttpSession

session = AiohttpSession(timeout=30)
app = LazyGram(token=token, session=session)
```

For advanced aiogram setup, construct a `Dispatcher` yourself and pass it to
`LazyGram`. When doing so, do not also pass `storage`:

```python
from aiogram import Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

dispatcher = Dispatcher(storage=MemoryStorage())
app = LazyGram(token=token, dispatcher=dispatcher)
```

## Lifecycle

`await app.run()` delegates to `Dispatcher.start_polling()`. Keyword arguments are
forwarded to aiogram, for example:

```python
await app.run(
    allowed_updates=["message", "callback_query"],
    close_bot_session=True,
)
```

aiogram owns polling shutdown and closes the bot session by default. When not using
polling, call `await app.close()` after using the bot manually.

Logging is opt-in; call `configure_logging()` if you want LazyGram's default INFO
logging to stdout. LazyGram does not modify the root logger merely by being imported.

## Migrating from LazyGram 1.x

LazyGram 1.x required every bot to inherit from `LazyGram` and implement
`register_handler()`:

```python
class MyBot(LazyGram):
    def register_handler(self):
        self.router.message.register(self.cmd_start, Command("start"))
```

In 2.x, define normal aiogram routers and compose them:

```python
router = Router()
router.message.register(cmd_start, Command("start"))

async def main():
    app = LazyGram(token=token)
    app.include_router(router)
    await app.run()
```

Move handler methods into feature modules or normal service classes when state is
needed. Do not put all bot state into one global list; use aiogram FSM or explicit
service dependencies instead.

## Development

```bash
uv sync --group dev
uv run ruff check .
uv run ruff format --check .
uv run pytest
uv build
```
