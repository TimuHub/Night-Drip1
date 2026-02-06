# Night Drip

**Pastel-goth визуальная новелла:** ночная кофейня, бариста, кот, диалоги и «сталкинг» в фейковом браузере — судьбы гостей и романтика через слова.

Проект **только на Ren'Py**. Игра офлайн: пользователь скачивает APK и играет без интернета. Никаких API и веб-стеков нет. Все картинки кладутся в папки ассетов вручную.

---

## Как запустить и собрать APK

### Требования

- **Ren'Py** — https://www.renpy.org/latest.html  
- Для сборки Android: Java JDK 8 или 11 (лаунчер при первом билде попросит указать путь).

### Запуск игры (ПК)

1. Установите Ren'Py, откройте **Ren'Py Launcher**.
2. **List Projects** → **Add** → выберите папку **NightDrip** (корень репозитория, где лежат `game/`, `README.md`).
3. Выберите проект **Night Drip** → **Launch Project**.

### Сборка APK (Android)

1. В лаунчере выберите проект **Night Drip**.
2. **Build** → **Android**.
3. При первом разе: скачать Android SDK/NDK, указать путь к JDK.
4. Готовый APK будет в `NightDrip/android/dist/` (например, `Night Drip-1.0.apk`).

Подробно: [BUILD_APK.md](BUILD_APK.md).

---

## Ассеты (картинки)

Ren'Py читает ресурсы **только из папки `game/`**. Нужны:

- **Фоны** — в `game/bg/` (jpg/png).
- **Спрайты персонажей** — в `game/ch/` (png).

Исходники можно хранить в `assets/bg/` и `assets/ch/`, но для запуска игры они должны быть скопированы в `game/bg/` и `game/ch/`. На Windows (PowerShell из корня проекта):

```powershell
New-Item -ItemType Directory -Force -Path game\bg, game\ch
Copy-Item -Path assets\bg\* -Destination game\bg\
Copy-Item -Path assets\ch\* -Destination game\ch\
```

Список фонов и спрайтов для генерации/подбора: [ASSETS_NANA_BANANA.md](ASSETS_NANA_BANANA.md). Новые файлы добавляются в `game/characters.rpy` (объявление изображений).

**Что ещё исправить, каких картинок не хватает, почему не Buildozer:** [CHECKLIST_FIXES_AND_ASSETS.md](CHECKLIST_FIXES_AND_ASSETS.md).

---

## Структура проекта

| Папка / файл | Назначение |
|--------------|------------|
| **game/** | Вся игра Ren'Py: сценарий, экраны, GUI, данные |
| **game/script.rpy** | Основной сценарий |
| **game/characters.rpy** | Персонажи и изображения (фоны, спрайты) |
| **game/screens.rpy** | Экраны: телефон, мини-игра кофе, браузер (сталкинг) |
| **game/gui.rpy** | Стиль pastel-goth |
| **game/bg/**, **game/ch/** | Фоны и спрайты (обязательно для запуска) |
| **game/data/** | JSON: персонажи, состояние кафе (используются игрой) |
| **assets/** | Исходные ассеты (копировать в game/bg, game/ch) |
| **docs/** | Концепт, архитектура, контент-пайплайн |
| **BUILD_APK.md** | Пошаговая сборка APK через Ren'Py |

---

## Концепт (кратко)

- **Одна смена** ≈ 10–15 мин; диалоги, выбор тона, доверие (trust).
- **Сталкинг:** после смены — «браузер» в игре, ключевое слово → одна страница с инсайтом; использовать знание в лоб — риск потери доверия.
- **Кафе** меняется от решений (постеры, предметы, тени у окна).
- **Романтика** — через понимание человека и честные ответы.

Подробнее: [docs/CONCEPT_DEEP.md](docs/CONCEPT_DEEP.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Опыт игрока и TikTok: [docs/PLAYER_AND_TIKTOK.md](docs/PLAYER_AND_TIKTOK.md). Расширение контента: [docs/EXTENDING.md](docs/EXTENDING.md).

---

## Чек-лист перед сборкой APK

- [ ] В `game/bg/` и `game/ch/` есть нужные картинки.
- [ ] В лаунчере проект **Launch** запускается без ошибок.
- [ ] **Build** → **Android**; при первом разе настроены SDK/NDK и JDK.
- [ ] APK лежит в `NightDrip/android/dist/`.

Игра распространяется одним APK; интернет в игре не используется.
