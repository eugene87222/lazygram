from typing import Any, Self

from aiogram import Bot, Dispatcher, Router
from aiogram.client.session.base import BaseSession
from aiogram.fsm.storage.base import BaseStorage

from .config import LazyGramConfig


class LazyGram:
    """A small composition-based application wrapper around aiogram.

    LazyGram creates and owns one Bot and Dispatcher. Feature routers are
    registered explicitly by the application.
    """

    def __init__(
        self,
        token: str,
        *,
        config: LazyGramConfig | None = None,
        storage: BaseStorage | None = None,
        session: BaseSession | None = None,
        dispatcher: Dispatcher | None = None,
    ) -> None:
        if dispatcher is not None and storage is not None:
            raise ValueError("Pass either dispatcher or storage, not both.")
        if not token or not token.strip():
            raise ValueError("A non-empty Telegram bot token is required.")

        self.config = config or LazyGramConfig()
        self.bot = Bot(
            token=token,
            default=self.config.default_bot_properties,
            session=session,
        )
        self.dispatcher = (
            dispatcher if dispatcher is not None else Dispatcher(storage=storage)
        )

    def include_router(self, router: Router) -> Self:
        """Attach one feature router to the application."""
        self.dispatcher.include_router(router)
        return self

    def include_routers(self, *routers: Router) -> Self:
        """Attach multiple feature routers in the supplied order."""
        for router in routers:
            self.include_router(router)
        return self

    async def run(self, **polling_options: Any) -> None:
        """Start aiogram polling and delegate shutdown to Dispatcher."""
        await self.dispatcher.start_polling(self.bot, **polling_options)

    async def close(self) -> None:
        """Close the HTTP session when managing the bot outside polling."""
        await self.bot.session.close()
