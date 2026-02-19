"""
Тесты конфигурации и логики ботов.
Запуск: pytest tests/ -v
"""
import os
import pytest

# Загружаем .env до импорта bot
os.environ.setdefault("BOT_MAIN_TOKEN", "1:test")
os.environ.setdefault("BOT_TRAINER_TOKEN", "2:test")
os.environ.setdefault("BOT_BARBER_TOKEN", "3:test")
os.environ.setdefault("BOT_STORE_TOKEN", "4:test")
os.environ.setdefault("BOT_PHONES_TOKEN", "5:test")
os.environ.setdefault("WEBAPP_BASE_URL", "https://example.com")
os.environ.setdefault("CONTACT_URL", "https://t.me/test")


def test_imports():
    """Проверка импорта модулей."""
    from config import BOT_PROFILES
    from bot import get_config, BOT_KEYS, build_main_keyboard, _get_user_greeting

    assert "main" in BOT_PROFILES
    assert "main" in BOT_KEYS


def test_get_config_main():
    """Конфиг main-бота содержит нужные поля."""
    from bot import get_config

    cfg = get_config("main")
    assert "token" in cfg
    assert "webapp_url" in cfg
    assert "welcome_template" in cfg
    assert "faq_text" in cfg
    assert "contact_url" in cfg
    assert "presentation_url" in cfg
    assert "main_faq" not in str(cfg.get("faq_text", ""))  # callback в коде, не в тексте


def test_get_config_demo_bots():
    """Конфиг демо-ботов."""
    from bot import get_config

    for key in ("trainer", "barber", "store", "phones"):
        cfg = get_config(key)
        assert cfg["token"]
        assert cfg["webapp_url"].startswith("http")
        assert "welcome" in cfg or "button_text" in cfg


def test_main_keyboard():
    """Клавиатура main-бота содержит 3 кнопки."""
    from bot import get_config, build_main_keyboard

    cfg = get_config("main")
    kbd = build_main_keyboard(cfg)
    assert len(kbd.inline_keyboard) == 3
    texts = [row[0].text for row in kbd.inline_keyboard]
    joined = " ".join(texts)
    assert "FAQ" in joined
    assert "консультация" in joined.lower()
    assert "Презентация" in joined or "презентация" in joined.lower()


def test_user_greeting():
    """Приветствие с именем/ником."""
    from bot import _get_user_greeting
    from telegram import User

    # С first_name
    u = User(id=1, is_bot=False, first_name="Иван")
    assert ", Иван" in _get_user_greeting(u)

    # С username
    u2 = User(id=2, is_bot=False, first_name="", username="testuser")
    assert "@testuser" in _get_user_greeting(u2)


def test_welcome_template_replacement():
    """Шаблон приветствия с подстановкой имени."""
    from bot import _get_user_greeting
    from telegram import User

    user = User(id=1, is_bot=False, first_name="Анна")
    name = _get_user_greeting(user)
    welcome = "Привет{name}!".replace("{name}", name)
    assert "Анна" in welcome
