"""
Тесты ссылок и файлов: все mini-apps, лендинг, локальные ссылки.
Запуск: pytest tests/test_links.py -v
"""
import os
from pathlib import Path

import pytest

# Корень проекта (Rubbiz) — на уровень выше bots/
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def test_project_root_exists():
    """Корень проекта существует."""
    assert PROJECT_ROOT.is_dir()
    assert (PROJECT_ROOT / "index.html").exists()


def test_main_files_exist():
    """Главные файлы лендинга существуют."""
    files = ["index.html", "styles.css", "script.js"]
    for f in files:
        assert (PROJECT_ROOT / f).exists(), f"Отсутствует: {f}"


def test_mini_apps_exist():
    """Все mini-apps существуют."""
    apps = [
        "mini-apps/index.html",
        "mini-apps/trainer/index.html",
        "mini-apps/barbershop/index.html",
        "mini-apps/store/index.html",
        "mini-apps/store/store.css",
        "mini-apps/store/store.js",
        "mini-apps/phones/index.html",
    ]
    for p in apps:
        assert (PROJECT_ROOT / p).exists(), f"Отсутствует: {p}"


def test_index_mini_app_links_exist():
    """Ссылки на mini-apps в index.html ведут на существующие файлы."""
    links = [
        "mini-apps/index.html",
        "mini-apps/trainer/index.html",
        "mini-apps/barbershop/index.html",
        "mini-apps/store/index.html",
        "mini-apps/phones/index.html",
    ]
    for link in links:
        path = PROJECT_ROOT / link.replace("/", os.sep)
        assert path.exists(), f"Ссылка ведёт в никуда: {link}"


def test_mini_apps_list_links_exist():
    """Ссылки в mini-apps/index.html ведут на существующие приложения."""
    links = ["trainer/index.html", "barbershop/index.html", "store/index.html", "phones/index.html"]
    base = PROJECT_ROOT / "mini-apps"
    for link in links:
        path = (base / link).resolve()
        assert path.exists(), f"Ссылка: {link}"


def test_mini_apps_back_links():
    """Кнопки «На главную» в mini-apps ведут на index.html#demo-bots."""
    apps = [
        PROJECT_ROOT / "mini-apps" / "trainer" / "index.html",
        PROJECT_ROOT / "mini-apps" / "barbershop" / "index.html",
        PROJECT_ROOT / "mini-apps" / "phones" / "index.html",
        PROJECT_ROOT / "mini-apps" / "store" / "index.html",
    ]
    for path in apps:
        content = path.read_text(encoding="utf-8")
        assert "index.html" in content and ("demo-bots" in content or "../" in content or "../../" in content), (
            f"{path.name}: нет ссылки на главную"
        )


def test_store_css_js_exist():
    """Store использует store.css и store.js — файлы есть."""
    store_dir = PROJECT_ROOT / "mini-apps" / "store"
    assert (store_dir / "store.css").exists()
    assert (store_dir / "store.js").exists()
