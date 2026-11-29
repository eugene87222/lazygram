from unittest.mock import AsyncMock

from aiogram import Dispatcher, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

import pytest

from lazygram import LazyGram, LazyGramConfig

BOT_TOKEN = "123456:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghi"


@pytest.mark.asyncio
async def test_default_parse_mode_is_html():
    app = LazyGram(BOT_TOKEN)
    try:
        assert app.bot.default.parse_mode == ParseMode.HTML
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_custom_default_properties():
    config = LazyGramConfig(
        default_bot_properties=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN)
    )
    app = LazyGram(BOT_TOKEN, config=config)
    try:
        assert app.bot.default.parse_mode == ParseMode.MARKDOWN
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_router_composition():
    app = LazyGram(BOT_TOKEN)
    first, second = Router(), Router()
    try:
        assert app.include_routers(first, second) is app
        assert first.parent_router is app.dispatcher
        assert second.parent_router is app.dispatcher
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_storage_injection():
    storage = MemoryStorage()
    app = LazyGram(BOT_TOKEN, storage=storage)
    try:
        assert app.dispatcher.fsm.storage is storage
    finally:
        await app.close()
        await storage.close()


@pytest.mark.asyncio
async def test_existing_dispatcher_injection():
    dispatcher = Dispatcher()
    app = LazyGram(BOT_TOKEN, dispatcher=dispatcher)
    try:
        assert app.dispatcher is dispatcher
    finally:
        await app.close()


@pytest.mark.asyncio
async def test_run_forwards_polling_options():
    app = LazyGram(BOT_TOKEN)
    mocked = AsyncMock()
    app.dispatcher.start_polling = mocked
    try:
        await app.run(polling_timeout=15, handle_signals=False)
        mocked.assert_awaited_once_with(
            app.bot, polling_timeout=15, handle_signals=False
        )
    finally:
        await app.close()


def test_dispatcher_and_storage_are_mutually_exclusive():
    with pytest.raises(ValueError):
        LazyGram(BOT_TOKEN, dispatcher=Dispatcher(), storage=MemoryStorage())


def test_empty_token_is_rejected():
    with pytest.raises(ValueError):
        LazyGram(" ")
