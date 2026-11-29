# lazygram

A small composition-based application layer for aiogram.

## Requirements

- Linux
- Python 3.12
- uv

## Install uv on Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Restart your shell or source the uv environment file as instructed by the installer, then check:

```bash
uv --version
uv python install 3.12
```

Official installation guide: https://docs.astral.sh/uv/getting-started/installation/

## Develop LazyGram

```bash
git clone https://github.com/eugene87222/lazygram.git
cd lazygram
git switch refactor/full-migration-python312-aiogram334
uv sync --group dev
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv build
```

## Use the composition API

```python
import asyncio
import os

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from lazygram import LazyGram, configure_logging

router = Router(name="commands")


@router.message(Command("start"))
async def start(message: Message) -> None:
    await message.answer("Hello!")


async def main() -> None:
    configure_logging()
    app = LazyGram(token=os.environ["BOT_TOKEN"])
    app.include_router(router)
    await app.run()


if __name__ == "__main__":
    asyncio.run(main())
```

LazyGram preserves HTML as its default parse mode. Routers are ordinary aiogram
routers and can be composed with `include_router` or `include_routers`. FSM storage,
a custom HTTP session, or a fully configured Dispatcher can be injected.

## Migrating from 1.x

The old abstract base class and `register_handler()` inheritance API were removed.
Create ordinary handler/router modules, construct `LazyGram`, include their routers,
then call `await app.run()`. See the four bot migration PRs for complete examples.

## Lifecycle

Polling and signal handling are delegated to aiogram's Dispatcher. By default,
aiogram closes the bot's HTTP session on polling shutdown. For manual Bot API use,
call `await app.close()` when finished.
