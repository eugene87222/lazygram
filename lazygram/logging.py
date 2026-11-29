import logging
import sys
from typing import TextIO


def configure_logging(
    level: int = logging.INFO,
    *,
    stream: TextIO | None = None,
) -> None:
    """Configure basic application logging.

    This helper is opt-in so importing or constructing LazyGram never changes
    the host application's root logger configuration.
    """
    logging.basicConfig(
        level=level,
        stream=stream if stream is not None else sys.stdout,
    )
