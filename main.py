#!/usr/bin/env python3
"""
Bot entry point.
"""

import logging
import os
import sys

from dotenv import load_dotenv
from telegram.ext import Application

from handlers import setup_handlers


logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def _get_env(var_name: str) -> str:
    value = os.getenv(var_name)
    if not value:
        logger.error("Missing required environment variable: %s", var_name)
        sys.exit(1)
    return value


def main() -> None:
    """Entry point for the bot."""
    load_dotenv()

    token = _get_env("TELEGRAM_BOT_TOKEN")

    application = Application.builder().token(token).build()

    setup_handlers(application)

    logger.info("Bot is starting...")

    # Burada asyncio.run() gerekmez!
    application.run_polling()


if __name__ == "__main__":
    main()
