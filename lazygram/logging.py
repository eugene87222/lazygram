import logging
import sys
from typing import TextIO


def configure_logging(
    level: int = logging.INFO,
    *,
    stream: TextIO | None = None,
) -> None:
    """Opt-in logging configuration; importing LazyGram has no logging side effects."""
    logging.basicConfig(
        level=level,
        stream=stream if stream is not None else sys.stdout,
    )
