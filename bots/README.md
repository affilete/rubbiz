# Telegram-боты для лендинга Rubbiz

## Что есть

- **Пять ботов** (main, тренер, барбершоп, магазин, ремонт телефонов) — один скрипт `bot.py`, конфиг в `.env` и `config.py`.
- У каждого бота: описание в профиле, короткое описание, приветствие, кнопка **слева** (меню) и **под чатом** — обе открывают Mini App.

## Шаг 1: Настроить .env

В папке `bots/` уже есть файл `.env` с токенами. Обязательно укажи **реальный HTTPS-адрес** сайта, где лежат мини-приложения:

```env
WEBAPP_BASE_URL=https://твой-домен.com
```

Файл `.env` не коммитится в git (см. корневой `.gitignore`).

## Шаг 2: Разместить мини-приложения по HTTPS

Mini App в Telegram открывается только по **HTTPS**.

- Размести на одном домене:
  - `mini-apps/trainer/` → `https://твой-домен.com/mini-apps/trainer/`
  - `mini-apps/barbershop/` → `https://твой-домен.com/mini-apps/barbershop/`
  - `mini-apps/phones/` → `https://твой-домен.com/mini-apps/phones/`
- Подойдут: Vercel, Netlify, GitHub Pages или любой хостинг с HTTPS.

## Тесты

```bash
cd bots
pip install -r requirements.txt
python -m pytest tests/ -v
```

**Что проверяют тесты:**
- `test_config.py` — конфиг ботов, клавиатура, приветствия
- `test_links.py` — файлы mini-apps существуют, ссылки на главной ведут на нужные страницы
- `test_webapp_urls.py` — каждый бот открывает свой mini-app (trainer→trainer/, barber→barbershop/ и т.д.)
- `test_http.py` — загрузка страниц по HTTP (нужен запущенный сервер: `python -m http.server 8080` в корне Rubbiz)

## Шаг 3: Запуск ботов

Установи зависимости:

```bash
cd bots
pip install -r requirements.txt
```

Запуск **каждого** бота в отдельном терминале (или через systemd/supervisor):

```bash
python bot.py main
python bot.py trainer
python bot.py barber
python bot.py store
python bot.py phones
```

При первом запуске бот выставит себе описание и короткое описание в Telegram (через Bot API).

## Описания и кнопки

- **Тренер** — короткое описание и текст про запись на тренировки, кнопка «📅 Открыть расписание и записаться».
- **Барбершоп** — запись к мастеру 24/7, кнопка «✂️ Записаться к мастеру».
- **Ремонт телефонов** — цена и заявка за минуту, кнопка «📱 Цены и заявка на ремонт».

Тексты можно поменять в `config.py`.

## Ссылки на лендинге

В `index.html` в блоке «Примеры ботов» замени ссылки на ботов на реальные username из BotFather (формат `https://t.me/UsernameБота`).

## Кнопка «Открыть» слева + Main Mini App

У каждого бота есть кнопка слева от поля ввода — она открывает мини-приложение. Код уже настраивает её через `setChatMenuButton` при запуске бота.

**Чтобы добавить кнопку «Открыть» в профиле бота** (Launch app на странице бота, видна до входа в чат):

1. Открой [@BotFather](https://t.me/botfather)
2. `/mybots` → выбери бота → **Bot Settings** → **Configure Mini App** (или **Menu Button**)
3. Включи Mini App и укажи URL (те же, что в `.env`):

| Бот | URL |
|-----|-----|
| Main | `https://affilete.github.io/rubbiz/index.html` |
| Тренер | `https://affilete.github.io/rubbiz/mini-apps/trainer/index.html` |
| Барбершоп | `https://affilete.github.io/rubbiz/mini-apps/barbershop/index.html` |
| Магазин | `https://affilete.github.io/rubbiz/mini-apps/store/index.html` |
| Ремонт телефонов | `https://affilete.github.io/rubbiz/mini-apps/phones/index.html` |

После этого приложение можно открыть: из чата (кнопка слева и под чатом) и из профиля бота (кнопка Launch app).

## Кнопка под чатом открывает заглушку?

Кнопка слева (меню) и кнопка под чатом должны открывать одно и то же приложение. В `.env` указаны явные URL с `index.html` — WebView стабильнее работает с прямыми ссылками.

**Если кнопка под чатом всё ещё показывает заглушку:**
1. Отправь боту `/start` заново — клавиатура обновится с актуальным URL.
2. В BotFather: Bot Settings → Configure Mini App — укажи домен (например `affilete.github.io`).
