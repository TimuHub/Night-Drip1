# Night Drip — Что исправить, чего не хватает, как собирать

---

## 1. Сборка: Buildozer НЕ подходит

| Вопрос | Ответ |
|--------|--------|
| **Смогу ли собрать в Buildozer?** | **Нет.** Buildozer — для **Kivy** и обычных Python-приложений. |
| **Как тогда собрать APK?** | **Только Ren'Py Launcher:** скачать Ren'Py → открыть проект (папка NightDrip) → **Build** → **Android**. |
| **main.py нужен?** | **Нет.** У Ren'Py нет main.py. Точка входа — `game/script.rpy`, label `start`. |

Итог: **сборка только через Ren'Py** (RAPT). Подробно: [BUILD_APK.md](BUILD_APK.md).

---

## 2. Что уже есть и работает

- **Фоны (game/bg/):** cafe_day, cafe_evening, cafe_morning, cafe_night, sophia_room, street_rain, park_autumn, studio — все файлы есть, объявлены в `game/characters.rpy`.
- **Спрайты (game/ch/):** sophia (happy, neutral, sad), leo (neutral, worried), cat — все есть.
- Сценарий, телефон, мини-игра, браузер (сталкинг), доверие, сохранения — реализованы в Ren'Py.

---

## 3. Картинки, которых нет (но код на них не опирается)

### 3.1 Браузер (сталкинг)

В `game/stalking.rpy` у каждой страницы указан путь к картинке, но **экран браузера их не показывает** (только текст title/body/warning). Папки `game/browser/` нет.

| Файл (если захочешь показывать картинки в браузере) | Назначение |
|-----------------------------------------------------|------------|
| `game/browser/sophia_art.png`   | Страница «art» (София, арт) |
| `game/browser/sophia_studio.png` | Страница «freelance» (студия) |
| `game/browser/leo_work.png`     | Страница «work» (Лео, работа) |
| `game/browser/leo_sleep.png`    | Страница «coffee» (Лео, бессонница) |
| `game/browser/student_debt.png` | Страница «долг» |
| `game/browser/influencer_depression.png` | Страница «депрессия» |

**Сейчас:** игра не падает без этих файлов. Чтобы картинки показывались в экране браузера, нужно:  
1) создать `game/browser/` и положить туда файлы (или заглушки);  
2) в `game/screens.rpy` в экране `browser_stalk` добавить отображение `current_browser_page.get("image")`.

### 3.2 Дополнительные эмоции (по ASSETS_NANA_BANANA.md)

В `game/characters.rpy` часть спрайтов **закомментирована** — файлов в `game/ch/` нет:

| Файл | Описание |
|------|----------|
| `ch/sophia_angry.png`   | София — злость |
| `ch/sophia_surprised.png` | София — удивление |
| `ch/sophia_embarrassed.png` | София — смущение |
| `ch/sophia_hopeful.png` | София — надежда |
| `ch/sophia_tired.png`   | София — усталость |
| `ch/leo_happy.png`      | Лео — улыбка |
| `ch/leo_sad.png`        | Лео — грусть |
| `ch/leo_angry.png`      | Лео — злость |
| `ch/leo_surprised.png`  | Лео — удивление |

После добавления файлов — раскомментировать и добавить в `game/characters.rpy`, например:

```renpy
image sophia angry = "ch/sophia_angry.png"
image leo happy = "ch/leo_happy.png"
```

### 3.3 Оверлеи кафе (модификаторы)

В коде есть флаги `cafe_modifiers` (poster_barista_wanted, artist_work_on_wall, silhouette_at_window, empty_frame и т.д.), но **ни один экран не рисует поверх фона картинки по этим флагам**. То есть логика «хороший/плохой исход» уже меняет флаги, а визуала (постер на стене, силуэт у окна и т.д.) пока нет.

| Файл (если делать оверлеи) | Когда показывать |
|---------------------------|-------------------|
| `game/bg/cafe_poster_barista.png` или в `game/overlays/` | poster_barista_wanted = True |
| `game/bg/cafe_poster_artist.png` | artist_work_on_wall = True |
| `game/bg/cafe_empty_frame.png` | empty_frame = True |
| `game/bg/cafe_silhouette_window.png` | silhouette_at_window = True |
| `game/bg/cafe_broken_mug.png` | по желанию |

Нужно будет в сценах кафе (например, в `script.rpy` / экранах) добавлять условный показ слоёв, например: `if cafe_modifiers["poster_barista_wanted"]: add "bg/cafe_poster_barista.png"`.

---

## 4. Возможные ошибки / что проверить

| Что | Где | Статус |
|-----|-----|--------|
| Шрифт VT323 | `game/gui.rpy`: `nd_font = None` | По умолчанию не используется. Чтобы включить: положить `VT323-Regular.ttf` в `game/gui/fonts/` и задать `nd_font = "gui/fonts/VT323-Regular.ttf"`. |
| Версия в двух местах | `game/options.rpy`: `config.version = "0.6.0"` и `game/definitions.rpy`: `game_version = "0.6.0"` | При релизе менять в обоих. |
| Экраны save/load | 5 слотов (1–5) | Работают; при необходимости можно расширить в `game/screens.rpy`. |

Отдельно стоит один раз пройти игру в Ren'Py Launcher от старта до конца демо и браузера — убедиться, что нет вылетов и что все переходы ожидаемые.

---

## 5. Краткий чеклист перед сборкой APK

- [ ] В папке `game/bg/` и `game/ch/` лежат все нужные для демо картинки (фоны и спрайты из раздела 2).
- [ ] В Launcher проект запускается без ошибок (**Launch Project**).
- [ ] Ren'Py установлен, при первом билде настроены Android SDK/NDK и JDK.
- [ ] **Build** → **Android** → дождаться окончания; APK будет в `NightDrip/android/dist/`.

**Сборка только через Ren'Py Launcher (Build → Android). Buildozer и main.py для этого проекта не используются.**
