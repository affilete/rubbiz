"""
HTTP-тесты: проверка загрузки страниц при запущенном локальном сервере.
Запуск: python -m http.server 8080 (в корне Rubbiz), затем pytest tests/test_http.py -v
Или: pytest tests/test_http.py -v --run-http (если добавить маркер)
"""
import os

import pytest

try:
    import requests
except ImportError:
    requests = None

BASE_URL = os.environ.get("TEST_BASE_URL", "http://localhost:8080")


@pytest.fixture(scope="module")
def server_available():
    """Проверка доступности сервера."""
    if requests is None:
        pytest.skip("requests не установлен")
    try:
        r = requests.get(BASE_URL, timeout=2)
        return r.status_code == 200
    except Exception:
        return False


@pytest.mark.skipif(requests is None, reason="requests не установлен")
class TestHttpPages:
    """Тесты загрузки страниц по HTTP."""

    def test_landing_loads(self, server_available):
        """Главная страница загружается."""
        if not server_available:
            pytest.skip("Сервер не запущен. Запустите: python -m http.server 8080 в корне Rubbiz")
        r = requests.get(f"{BASE_URL}/", timeout=5)
        assert r.status_code == 200
        assert "Rubbiz" in r.text or "rubbiz" in r.text.lower()

    def test_mini_apps_index_loads(self, server_available):
        """Страница mini-apps/index.html загружается."""
        if not server_available:
            pytest.skip("Сервер не запущен")
        r = requests.get(f"{BASE_URL}/mini-apps/", timeout=5)
        assert r.status_code == 200

    def test_trainer_loads(self, server_available):
        """Mini-app тренера загружается."""
        if not server_available:
            pytest.skip("Сервер не запущен")
        r = requests.get(f"{BASE_URL}/mini-apps/trainer/", timeout=5)
        r.encoding = "utf-8"
        assert r.status_code == 200
        assert "telegram" in r.text.lower() and "html" in r.text.lower()

    def test_barbershop_loads(self, server_available):
        """Mini-app барбершопа загружается."""
        if not server_available:
            pytest.skip("Сервер не запущен")
        r = requests.get(f"{BASE_URL}/mini-apps/barbershop/", timeout=5)
        r.encoding = "utf-8"
        assert r.status_code == 200
        assert "telegram" in r.text.lower() and "html" in r.text.lower()

    def test_store_loads(self, server_available):
        """Mini-app магазина загружается."""
        if not server_available:
            pytest.skip("Сервер не запущен")
        r = requests.get(f"{BASE_URL}/mini-apps/store/", timeout=5)
        r.encoding = "utf-8"
        assert r.status_code == 200
        assert "telegram" in r.text.lower() or "store" in r.text.lower()

    def test_phones_loads(self, server_available):
        """Mini-app ремонта телефонов загружается."""
        if not server_available:
            pytest.skip("Сервер не запущен")
        r = requests.get(f"{BASE_URL}/mini-apps/phones/", timeout=5)
        r.encoding = "utf-8"
        assert r.status_code == 200
        assert "telegram" in r.text.lower() or "html" in r.text.lower()
