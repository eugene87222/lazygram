from unittest.mock import AsyncMock

import pytest

from aiogram import Dispatcher, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from lazygram import LazyGram, LazyGramConfig


BOT_TOKEN = "123456:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghi"


@pytest.mark.asyncio
async def test_default_bot_properties_use_html_parse_mode() -> None:
    app = LazyGram(BOT_TOKEN)
    try:
        assert app.bot.default.parse_mode == ParseMode.HTML
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_custom_bot_properties_are_used() -> None:
    config = LazyGramConfig(
        default_bot_properties=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN)
    )
    app = LazyGram(BOT_TOKEN, config=config)
    try:
        assert app.bot.default.parse_mode == ParseMode.MARKDOWN
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_include_router_attaches_router_to_dispatcher() -> None:
    app = LazyGram(BOT_TOKEN)
    router = Router(name="feature")
    try:
        result = app.include_router(router)
        assert result is app
        assert router.parent_router is app.dispatcher
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_include_routers_attaches_routers_in_order() -> None:
    app = LazyGram(BOT_TOKEN)
    first = Router(name="first")
    second = Router(name="second")
    try:
        result = app.include_routers(first, second)
        assert result is app
        assert first.parent_router is app.dispatcher
        assert second.parent_router is app.dispatcher
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_custom_storage_is_passed_to_dispatcher() -> None:
    storage = MemoryStorage()
    app = LazyGram(BOT_TOKEN, storage=storage)
    try:
        assert app.dispatcher.fsm.storage is storage
    finally:
        await app.close()
        await storage.close()


def test_dispatcher_and_storage_cannot_be_passed_together() -> None:
    dispatcher = Dispatcher()
    with pytest.raises(ValueError, match="either an existing dispatcher or a storage"):
        LazyGram(BOT_TOKEN, dispatcher=dispatcher, storage=MemoryStorage())


def test_empty_token_is_rejected() -> None:
    with pytest.raises(ValueError, match="non-empty Telegram bot token"):
        LazyGram(" ")



@pytest.mark.asyncio
async def test_run_forwards_polling_options() -> None:
    app = LazyGram(BOT_TOKEN)
    start_polling = AsyncMock()
    app.dispatcher.start_polling = start_polling
    try:
        await app.run(polling_timeout=15, handle_signals=False)
        start_polling.assert_awaited_once_with(
            app.bot,
            polling_timeout=15,
            handle_signals=False,
        )
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_existing_dispatcher_can_be_injected() -> None:
    dispatcher = Dispatcher()
    app = LazyGram(BOT_TOKEN, dispatcher=dispatcher)
    try:
        assert app.dispatcher is dispatcher
    finally:
        await app.close()
