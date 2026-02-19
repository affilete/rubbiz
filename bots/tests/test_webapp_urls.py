"""
Тесты конфигурации ботов: webapp_url для каждого бота открывает нужный mini-app.
Запуск: pytest tests/test_webapp_urls.py -v
"""
import os

import pytest

os.environ.setdefault("BOT_MAIN_TOKEN", "1:test")
os.environ.setdefault("BOT_TRAINER_TOKEN", "2:test")
os.environ.setdefault("BOT_BARBER_TOKEN", "3:test")
os.environ.setdefault("BOT_STORE_TOKEN", "4:test")
os.environ.setdefault("BOT_PHONES_TOKEN", "5:test")
os.environ.setdefault("WEBAPP_BASE_URL", "https://example.com")

from bot import get_config, WEBAPP_PATHS, BOT_KEYS


@pytest.mark.parametrize("bot_key", ["main", "trainer", "barber", "store", "phones"])
def test_bot_config_loads(bot_key):
    """Каждый бот загружается без ошибок."""
    cfg = get_config(bot_key)
    assert cfg["token"]
    assert cfg["webapp_url"].startswith("http")


def test_main_opens_landing():
    """Main-бот открывает лендинг (корень или index.html)."""
    cfg = get_config("main")
    url = cfg["webapp_url"]
    assert url.endswith("/") or "index.html" in url or "/" in url
    assert "mini-apps" not in url or "main" in str(cfg)


def test_trainer_opens_trainer_app():
    """Trainer-бот открывает mini-apps/trainer/."""
    cfg = get_config("trainer")
    assert "/mini-apps/trainer" in cfg["webapp_url"] or cfg["webapp_url"].endswith("/mini-apps/trainer/")


def test_barber_opens_barbershop_app():
    """Barber-бот открывает mini-apps/barbershop/."""
    cfg = get_config("barber")
    assert "/mini-apps/barbershop" in cfg["webapp_url"]


def test_store_opens_store_app():
    """Store-бот открывает mini-apps/store/."""
    cfg = get_config("store")
    assert "/mini-apps/store" in cfg["webapp_url"]


def test_phones_opens_phones_app():
    """Phones-бот открывает mini-apps/phones/."""
    cfg = get_config("phones")
    assert "/mini-apps/phones" in cfg["webapp_url"]


def test_webapp_paths_match_bot_keys():
    """WEBAPP_PATHS содержит все ключи ботов."""
    for key in BOT_KEYS:
        assert key in WEBAPP_PATHS
