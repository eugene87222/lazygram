# lazygram

A lightweight, composition-based application layer around aiogram.

## Requirements

- Git
- Python 3.12 (uv can install it)
- uv

## 1. Install uv

**Windows (PowerShell)**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS / Linux**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Close and reopen your terminal if the uv command is not found, then verify:

```bash
uv --version
```

Official installation guide: https://docs.astral.sh/uv/getting-started/installation/

## 2. Install Python 3.12

You do not need to install Python separately:

```bash
uv python install 3.12
```

## 3. Set up LazyGram for development

```bash
git clone https://github.com/eugene87222/lazygram.git\ncd lazygram\ngit switch feat/lazygram-v2-composition\nuv sync --group dev
```

## 4. Run checks

```bash
uv run ruff check .\nuv run ruff format --check .\nuv run pytest\nuv build
```

uv creates and manages the local virtual environment. You do not need to activate it manually.

## Use LazyGram v2 in another project

Until v2 is published, add this to your project's pyproject.toml:

```toml
[project]\ndependencies = ["lazygram"]\n\n[tool.uv.sources]\nlazygram = { git = "https://github.com/eugene87222/lazygram.git", branch = "feat/lazygram-v2-composition" }
```

Then resolve and install:

```bash
uv lock\nuv sync
```

## Quick start

```python
import asyncio\nimport os\n\nfrom aiogram import Router\nfrom aiogram.filters import Command\nfrom aiogram.types import Message\nfrom lazygram import LazyGram, configure_logging\n\nrouter = Router()\n\n@router.message(Command("start"))\nasync def cmd_start(message: Message) -> None:\n    await message.answer("Hi!")\n\nasync def main() -> None:\n    configure_logging()\n    app = LazyGram(token=os.environ["BOT_TOKEN"])\n    app.include_router(router)\n    await app.run()\n\nif __name__ == "__main__":\n    asyncio.run(main())
```

The default parse mode remains HTML, matching LazyGram 1.x. Multiple feature routers can be composed with include_router() or include_routers(). FSM storage, a custom HTTP session, or a preconfigured Dispatcher can be injected.

## Migrating from LazyGram 1.x

LazyGram 1.x required each bot to inherit from LazyGram and implement register_handler(). Version 2 uses normal aiogram Router instances and composition. See the example above and the application/config modules for the new API.

## Development

```bash
uv sync --group dev\nuv run pytest\nuv run ruff check .\nuv build
```
