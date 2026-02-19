"""
Боты: основной (лендинг) + 3 демо (тренер, барбершоп, ремонт).
Токены и URL в .env.

Запуск:
  python bot.py main      — основной бот, открывает лендинг с примерами
  python bot.py trainer
  python bot.py barber
  python bot.py phones
"""
import asyncio
import os
import sys
import logging
from dotenv import load_dotenv
from telegram import (
    Update,
    WebAppInfo,
    KeyboardButton,
    ReplyKeyboardMarkup,
    MenuButtonWebApp,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

from config import BOT_PROFILES

load_dotenv()

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_KEYS = ("main", "trainer", "barber", "store", "phones")
ENV_TOKENS = {
    "main": "BOT_MAIN_TOKEN",
    "trainer": "BOT_TRAINER_TOKEN",
    "barber": "BOT_BARBER_TOKEN",
    "store": "BOT_STORE_TOKEN",
    "phones": "BOT_PHONES_TOKEN",
}
WEBAPP_PATHS = {
    "main": "/index.html",
    "trainer": "/mini-apps/trainer/index.html",
    "barber": "/mini-apps/barbershop/index.html",
    "store": "/mini-apps/store/index.html",
    "phones": "/mini-apps/phones/index.html",
}
# Можно задать URL мини-приложения явно в .env (например WEBAPP_BARBER_URL)
ENV_WEBAPP_URLS = {
    "main": "WEBAPP_MAIN_URL",
    "trainer": "WEBAPP_TRAINER_URL",
    "barber": "WEBAPP_BARBER_URL",
    "store": "WEBAPP_STORE_URL",
    "phones": "WEBAPP_PHONES_URL",
}


def get_config(bot_key: str):
    if bot_key not in BOT_KEYS:
        raise SystemExit(f"Укажите бота: {', '.join(BOT_KEYS)}")
    token = os.environ.get(ENV_TOKENS[bot_key])
    if not token:
        raise SystemExit(f"Добавьте {ENV_TOKENS[bot_key]} в .env")
    # Если в .env задан свой URL для этого бота — используем его
    explicit_url = os.environ.get(ENV_WEBAPP_URLS[bot_key])
    if explicit_url:
        webapp_url = explicit_url.strip().rstrip("/")
    else:
        base_url = (os.environ.get("WEBAPP_BASE_URL") or "https://example.com").rstrip("/")
        webapp_url = base_url + WEBAPP_PATHS[bot_key]
    profile = BOT_PROFILES[bot_key].copy()
    if bot_key == "main":
        profile["contact_url"] = os.environ.get("CONTACT_URL") or profile.get("contact_url") or "https://t.me/"
        base = (os.environ.get("WEBAPP_BASE_URL") or "https://affilete.github.io/rubbiz").rstrip("/")
        profile["presentation_url"] = os.environ.get("WEBAPP_MAIN_URL") or f"{base}/index.html"
    cfg = {
        "token": token,
        "webapp_url": webapp_url,
        "short_description": profile["short_description"],
        "description": profile["description"],
        "welcome": profile.get("welcome") or profile.get("welcome_template", ""),
        "welcome_template": profile.get("welcome_template"),
        "button_text": profile["button_text"],
    }
    if bot_key == "main":
        cfg["contact_url"] = profile.get("contact_url", "https://t.me/")
        cfg["presentation_url"] = profile.get("presentation_url") or "https://affilete.github.io/rubbiz/index.html"
        cfg["faq_text"] = profile.get("faq_text", "")
    return cfg


def build_main_keyboard(cfg: dict):
    """Клавиатура для main-бота: FAQ, Консультация, Презентация."""
    presentation_url = cfg.get("presentation_url", cfg.get("webapp_url", "https://affilete.github.io/rubbiz"))
    inline_kbd = InlineKeyboardMarkup([
        [InlineKeyboardButton("❓ FAQ", callback_data="main_faq")],
        [InlineKeyboardButton("✉️ Бесплатная консультация", url=cfg.get("contact_url", "https://t.me/"))],
        [InlineKeyboardButton("📱 Презентация ещё раз", web_app=WebAppInfo(url=presentation_url))],
    ])
    return inline_kbd


def _get_user_greeting(user) -> str:
    """Имя или ник для приветствия."""
    if user.first_name:
        return f", {user.first_name}"
    if user.username:
        return f", @{user.username}"
    return ""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    cfg = context.bot_data["bot_config"]
    bot_key = context.bot_data.get("bot_key", "")

    if bot_key == "main" and cfg.get("welcome_template"):
        user = update.effective_user
        name = _get_user_greeting(user)
        welcome = (cfg["welcome_template"] or "").replace("{name}", name)
        context.user_data["welcome"] = welcome  # для кнопки «Назад» в FAQ
        inline_kbd = build_main_keyboard(cfg)
        await update.message.reply_html(welcome, reply_markup=inline_kbd)
    else:
        # Inline-кнопка «Открыть» под приветствием (как на скриншоте)
        inline_open = InlineKeyboardMarkup([
            [InlineKeyboardButton("Открыть", web_app=WebAppInfo(url=cfg["webapp_url"]))],
        ])
        await update.message.reply_html(cfg["welcome"], reply_markup=inline_open)
        await update.message.reply_text(
            "⬇️",
            reply_markup=ReplyKeyboardMarkup.from_button(
                KeyboardButton(text=cfg["button_text"], web_app=WebAppInfo(url=cfg["webapp_url"])),
                resize_keyboard=True,
            ),
        )


async def callback_faq(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показать FAQ — редактируем сообщение (без спама), добавляем кнопку Назад."""
    cfg = context.bot_data["bot_config"]
    query = update.callback_query
    await query.answer()
    kbd_back = InlineKeyboardMarkup([[InlineKeyboardButton("← Назад", callback_data="main_back")]])
    await query.edit_message_text(
        cfg.get("faq_text", "FAQ в разработке."),
        reply_markup=kbd_back,
        parse_mode="HTML",
    )


async def callback_back(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Назад — возврат к главному окну как после /start (приветствие + те же кнопки)."""
    cfg = context.bot_data["bot_config"]
    query = update.callback_query
    await query.answer()
    welcome = context.user_data.get(
        "welcome",
        (cfg.get("welcome_template", "") or "").replace("{name}", ""),
    )
    inline_kbd = build_main_keyboard(cfg)
    await query.edit_message_text(welcome, reply_markup=inline_kbd, parse_mode="HTML")


async def handle_main_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    cfg = context.bot_data["bot_config"]
    text = (update.message.text or "").strip().lower()
    if cfg["button_text"].lower() in text:
        return
    if "faq" in text or "вопрос" in text or "часто" in text:
        await update.message.reply_html(cfg.get("faq_text", "FAQ в разработке."))
    elif "консульт" in text or "связаться" in text or "написать" in text or "связь" in text:
        url = cfg.get("contact_url", "https://t.me/")
        await update.message.reply_html(f"✉️ <b>Бесплатная консультация</b>\n\nНапишите: {url}")


async def post_init(application: Application) -> None:
    cfg = application.bot_data["bot_config"]
    await application.bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text=cfg["button_text"], web_app=WebAppInfo(url=cfg["webapp_url"]))
    )
    try:
        await application.bot.set_my_short_description(short_description=cfg["short_description"], language_code="ru")
        await application.bot.set_my_description(description=cfg["description"], language_code="ru")
        logger.info("Описание и короткое описание бота обновлены")
    except Exception as e:
        logger.warning("Не удалось обновить описание бота: %s", e)


def main() -> None:
    # Python 3.10+ / Windows: в главном потоке нет event loop по умолчанию
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    try:
        asyncio.get_event_loop()
    except RuntimeError:
        asyncio.set_event_loop(asyncio.new_event_loop())

    bot_key = (sys.argv[1] or "").strip().lower()
    if bot_key not in BOT_KEYS:
        print(f"Использование: python bot.py {{{' | '.join(BOT_KEYS)}}}")
        raise SystemExit(1)

    cfg = get_config(bot_key)
    if "example.com" in cfg["webapp_url"] or "your-site" in cfg["webapp_url"]:
        logger.warning("Замените WEBAPP_BASE_URL в .env на реальный HTTPS-адрес вашего сайта")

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
    logger.info("Запуск бота: %s", bot_key)
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
