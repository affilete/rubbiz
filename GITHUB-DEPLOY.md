# Загрузка Rubbiz на GitHub — всё сразу работает

## Шаг 1: Создай репозиторий на GitHub

1. Зайди на https://github.com/new
2. Имя: `rubbiz` (или любое)
3. **Public**
4. **НЕ** ставь галочки README, .gitignore, license — проект уже есть
5. **Create repository**

## Шаг 2: Загрузи проект через терминал

Открой PowerShell или CMD в папке `c:\Users\User\Desktop\Rubbiz` и выполни:

```powershell
cd c:\Users\User\Desktop\Rubbiz

git init
git add .
git commit -m "Rubbiz: лендинг, mini-apps, боты"
git branch -M main
git remote add origin https://github.com/ТВОЙ_ЛОГИН/rubbiz.git
git push -u origin main
```

**Замени** `ТВОЙ_ЛОГИН` на свой username GitHub (например `affilete`).

## Шаг 3: Включи GitHub Pages

1. Открой репо на GitHub → **Settings** → **Pages**
2. **Source** → **Deploy from a branch**
3. **Branch** → `main` → папка `/ (root)`
4. **Save**

Через 1–2 минуты сайт будет доступен:  
`https://ТВОЙ_ЛОГИН.github.io/rubbiz/`

## Шаг 4: В ботах укажи этот URL

В `bots/.env`:

```
WEBAPP_BASE_URL=https://ТВОЙ_ЛОГИН.github.io/rubbiz
```

Запусти ботов — mini-apps будут открываться по этому адресу.

## Что уже в проекте

| Файл/папка | Описание |
|------------|----------|
| `index.html`, `styles.css`, `script.js` | Лендинг |
| `mini-apps/trainer/` | Запись на тренировку |
| `mini-apps/barbershop/` | Запись в барбершоп |
| `mini-apps/store/` | Магазин |
| `mini-apps/phones/` | Ремонт телефонов |
| `bots/` | Python-боты (токены в .env, не в репо) |

`.env` не коммитится — токены остаются только у тебя.
