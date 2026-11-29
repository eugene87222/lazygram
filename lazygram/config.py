from dataclasses import dataclass, field

from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode


@dataclass(frozen=True, slots=True)
class LazyGramConfig:
    """Default properties used when creating an aiogram Bot."""

    default_bot_properties: DefaultBotProperties = field(
        default_factory=lambda: DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
