# Почему не открываются mini-apps (тренер, барбершоп, магазин, телефоны)

**Причина:** папка `mini-apps` не загружена в репозиторий на GitHub. Сайт по адресу `affilete.github.io/rubbiz/` отдаёт только то, что есть в репо. Папки `mini-apps` там нет → 404.

**Адреса в боте верные.** Нужно добавить файлы в GitHub.

---

## Что сделать

### Вариант 1: Через GitHub Desktop или сайт

1. Открой https://github.com/affilete/rubbiz  
2. Нажми **Add file** → **Upload files**  
3. Перетащи сюда папку `mini-apps` из `c:\Users\User\Desktop\Rubbiz\`  
   (или по очереди: `mini-apps/trainer`, `mini-apps/barbershop`, `mini-apps/store`, `mini-apps/phones`, `mini-apps/index.html`)  
4. Напиши коммит и нажми **Commit changes**

### Вариант 2: Через терминал (если проект уже связан с git)

```bash
cd c:\Users\User\Desktop\Rubbiz
git add mini-apps/
git status
git commit -m "Add mini-apps for bots"
git push
```

### Вариант 3: Первый раз настраиваешь репо

```bash
cd c:\Users\User\Desktop\Rubbiz
git init
git add .
git commit -m "Add full project including mini-apps"
git branch -M main
git remote add origin https://github.com/affilete/rubbiz.git
git push -u origin main
```

---

После загрузки GitHub Pages обновится за 1–2 минуты. Тогда mini-apps начнут открываться в ботах.
