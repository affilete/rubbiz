"""
Запуск всех 4 ботов в одном окне.
"""
import asyncio
import logging
import sys
import threading

from dotenv import load_dotenv

load_dotenv()

# Настройка логирования
logging.basicConfig(
    format="%(asctime)s - [%(name)s] %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Уменьшаем шум от httpx
logging.getLogger("httpx").setLevel(logging.WARNING)


def run_bot(bot_key: str) -> None:
    """Запуск одного бота в своём потоке."""
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    try:
        asyncio.get_event_loop()
    except RuntimeError:
        asyncio.set_event_loop(asyncio.new_event_loop())

    from bot import get_config, post_init, start, callback_faq, callback_back, handle_main_buttons
    from telegram import Update
    from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

    try:
        cfg = get_config(bot_key)
        logger.info("Бот %s открывает: %s", bot_key, cfg["webapp_url"])
    except SystemExit as e:
        logger.warning("Пропуск %s: %s", bot_key, e)
        return

    app = (
        Application.builder()
        .token(cfg["token"])
        .post_init(post_init)
        .build()
    )
    app.bot_data["bot_config"] = cfg
    app.bot_data["bot_key"] = bot_key
    app.add_handler(CommandHandler("start", start))
    if bot_key == "main" and cfg.get("faq_text"):
        app.add_handler(CallbackQueryHandler(callback_faq, pattern="^main_faq$"))
        app.add_handler(CallbackQueryHandler(callback_back, pattern="^main_back$"))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_main_buttons))
    logger.info("Бот %s запущен", bot_key)
    app.run_polling(allowed_updates=Update.ALL_TYPES)


def main() -> None:
    bots = ("main", "trainer", "barber", "store", "phones")
    threads = []
    for key in bots:
        t = threading.Thread(target=run_bot, args=(key,), name=f"bot-{key}")
        t.daemon = False
        t.start()
        threads.append(t)

    logger.info("Все 4 бота запущены в одном окне. Ctrl+C — остановить.")
    for t in threads:
        t.join()


if __name__ == "__main__":
    main()
