"""
Message and command handlers for the Telegram bot.
"""

from __future__ import annotations

from typing import Final

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)


WELCOME_TEXT: Final[str] = (
    "Merhaba! 👋\n\n"
    "Ben basit bir echo botuyum. Bana ne yazarsan aynen geri yollarım.\n"
    "Ayrıca ileride /ai komutuyla Ollama üzerinden yanıt verme özelliği "
    "eklenecek.\n\n"
    "Şimdilik deneyin: herhangi bir metin gönderin!"
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    /start komutu: kullanıcıyı karşılar.

    Args:
        update: Güncelleme nesnesi.
        context: Handler bağlamı.
    """
    await update.message.reply_text(WELCOME_TEXT, parse_mode=ParseMode.HTML)


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Basit echo handler: gelen mesajı aynen geri gönderir.

    Args:
        update: Güncelleme nesnesi.
        context: Handler bağlamı.
    """
    if not update.message or not update.message.text:
        return

    await update.message.reply_text(update.message.text)


def setup_handlers(application: Application) -> None:
    """
    Uygulamaya tüm handler'ları ekler.

    Args:
        application: PTB Application örneği.
    """
    application.add_handler(CommandHandler("start", start))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, echo)
    )
