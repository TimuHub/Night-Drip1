# Night Drip — Ассеты для генерации (Nana Banana)

Цель этого файла — быть **полной спецификацией ассетов** (200+ штук на будущее), согласованной с кодом (`game/*.rpy`) и документами (`docs/*`).  
Все арты генерируются/рисуются отдельно и кладутся в `game/bg/`, `game/ch/`, `game/browser/`, `game/ui/` и т.д.

Стиль везде один:

- **pastel goth**, ночной город, неон, дождь;
- 2D, hand‑drawn / иллюстрация, мягкий свет;
- минимум деталей лица (рот и нос почти не видны), эмоции через взгляд и позу;
- формат **PNG с прозрачностью** для персонажей/оверлеев, **JPG/PNG** для фонов и страниц браузера.

---

## 0. Что уже есть в репозитории (и как это связано с кодом)

### 0.1 Фоны (`game/bg/`) — уже реализованы и используются в коде

| Файл | ID в коде | Где используется |
|------|-----------|------------------|
| `cafe_morning.jpg` | `image bg cafe_morning` | будущие сцены утреннего кафе |
| `cafe_day.jpg` | `image bg cafe_day` | `day1_sophia_talk`, `dialogue_sophia_day2`, дневные сцены |
| `cafe_evening.jpg` | `image bg cafe_evening` | будущие смены «evening» |
| `cafe_night.jpg` | `image bg cafe_night` | `day1_leo`, ночное кафе |
| `sophia_room.jpg` | `image bg room_messy` | `start`, `shift_end`, `demo_end`, main_menu фон |
| `street_rain.jpg` | `image bg street_night` | `after_phone` (улица под дождём) |
| `park_autumn.jpg` | `image bg park_autumn` | будущие сцены парка |
| `studio.jpg` | `image bg studio` | будущие сцены студии / арт-арки |

### 0.2 Спрайты (`game/ch/`) — уже реализованы и используются

| Файл | ID в коде | Где используется |
|------|-----------|------------------|
| `sophia_happy.png` | `image sophia happy` | ветки, где София радуется (день 1, день 2) |
| `sophia_neutral.png` | `image sophia neutral` | стартовые сцены Софии, большинство диалогов |
| `sophia_sad.png` | `image sophia sad` | тяжёлые реплики, ветки боли/предательства |
| `leo_neutral.png` | `image leo neutral` | все первые появления Лео, базовое состояние |
| `leo_worried.png` | `image leo worried` | когда он открывается или тревожится |
| `cat.png` | `image cat` (+ варианты через Transform) | индикатор атмосферы в start / shift_end / demo_end |

Позиции и анимации в коде:

- София и Лео: `show sophia/leo <emotion> at nd_right_slide` — справа снизу, мягкий слайд внутрь, **поверх фона** (scene bg).  
- Кот: трансформы `nd_cat_calm/alert/hiding` ставят его слева внизу; анимация «alert» делает лёгкий зум‑пульс.  
- Всё это уже **корректно рассчитано**: персонажи не «за фоном» и не за пределами экрана.

---

## 1. Фоны (BG) — базовые + вариации (≈40 ассетов)

> Папка: `game/bg/`  
> В коде объявляются через `image bg <id> = "bg/<filename>"`.

### 1.1 Кафе: базовые состояния (есть в коде, можно добить вариации)

Эти фоны уже объявлены в `characters.rpy`, но можно нагенерить **несколько версий** (чтобы в будущем реагировать на tension / исходы):

| ID | Файл | Статус | Краткий промпт |
|----|------|--------|----------------|
| `cafe_morning` | `cafe_morning.jpg` | уже есть | *cozy pastel-goth coffee shop interior, early morning, soft blue light through windows, few customers silhouettes, wooden counter, mint and lavender tones, lo-fi anime style, no text* |
| `cafe_day` | `cafe_day.jpg` | уже есть | *same cafe interior, daytime, soft warm sunlight, more people silhouettes blurred, barista counter visible, pastel mint & pink palette, anime VN background* |
| `cafe_evening` | `cafe_evening.jpg` | уже есть | *same cafe, golden-hour orange light, neon sign reflected in window, outside street slightly visible, cozy but slightly tired mood* |
| `cafe_night` | `cafe_night.jpg` | уже есть | *same cafe, night, strong blue-purple tones, neon «NIGHT DRIP» reflection, empty tables, focus on counter and window, rainy city outside* |

Рекомендуется сгенерировать **по 2–3 варианта** каждого состояния (в сумме ~10–12 файлов: `_v1`, `_v2`) для будущего использования по tension/дням.

### 1.2 Комната героя (дом)

| ID | Файл | Статус | Промпт |
|----|------|--------|--------|
| `room_messy` | `sophia_room.jpg` | уже есть (используется как `bg room_messy`) | *small messy bedroom, night rain on window, laptop on desk, clothes on chair, pastel-goth anime style, dark teal and violet palette, no people* |
| `room_calm_day` | `room_calm_day.jpg` | НУЖНО | *same bedroom, daytime soft light, slightly tidier, laptop closed, cat sleeping on bed, pastel-goth anime style* |
| `room_heavy_night` | `room_heavy_night.jpg` | НУЖНО | *same bedroom, night, stronger darkness, heavy rain, only laptop screen lighting room, more clutter, subtle horror vibe but still pastel-goth* |

### 1.3 Улица и город

| ID | Файл | Статус | Промпт |
|----|------|--------|--------|
| `street_night_rain` | `street_rain.jpg` | уже есть (`bg street_night`) | *rainy neon-lit city street at night, puddles reflecting signs, few cars, lo-fi anime VN background, no people* |
| `street_night_dry` | `street_night_dry.jpg` | НУЖНО | *same street without rain, wet asphalt hinting it rained before, more visible shop signs, distant silhouettes* |
| `alley_backdoor` | `alley_backdoor.jpg` | НУЖНО | *narrow alley behind cafe, back door with small «staff only» sign, trash bags, soft neon light spill, night, anime style* |
| `bus_stop_night` | `bus_stop_night.jpg` | НУЖНО | *lonely bus stop at night, rain, single street lamp, city in distance, pastel-goth mood* |

### 1.4 Парк, студия, другие места (под будущие арки)

| ID | Файл | Статус | Промпт |
|----|------|--------|--------|
| `park_autumn` | `park_autumn.jpg` | уже есть | *autumn park, red and yellow leaves, empty bench, distant city towers, overcast sky, soft anime style* |
| `park_night` | `park_night.jpg` | НУЖНО | *same park at night, damp paths, dim lanterns, silhouettes of trees, slight fog* |
| `studio_day` | `studio.jpg` | уже есть | *small design/art studio interior, desks, moodboard wall, drawings pinned, pastel tones, no people* |
| `studio_empty` | `studio_empty.jpg` | НУЖНО | *same studio but emptier, boxes, rolled posters, hint that someone left in a hurry* |
| `apartment_hallway` | `apartment_hallway.jpg` | НУЖНО | *dim hallway in old apartment building, doors with numbers, one door slightly open, warm light* |
| `bridge_city_night` | `bridge_city_night.jpg` | НУЖНО | *city bridge at night over river, reflections of lights, one person-sized silhouette could stand by the rail* |

Суммарно по фонам (с вариациями) получится 30–40 ассетов.

---

## 2. Персонажи (CH) — спрайты по эмоциям и позам (≈80–100 ассетов)

> Папка: `game/ch/`  
> В коде объявляются через `image <id> <emotion> = "ch/<filename>"` и показываются `show <id> <emotion> at nd_right_slide` / `nd_left_slide`.

### 2.1 Sophia

ID в коде: `sophia` (см. `game/characters.rpy`, `game/dialogue/sophia.rpy`).

**Уже есть:**

- `sophia_happy.png` — лёгкая искренняя радость;
- `sophia_neutral.png` — обычное состояние;
- `sophia_sad.png` — грусть / боль.

**Нужно добавить (минимум 5–7, лучше 8–10):**

| Файл | Привязка | Промпт |
|------|----------|--------|
| `sophia_angry.png` | конфликты, ветки про студию | *pastel-goth anime girl, dark purple hair, gothic choker, teal shirt, angry expression with eyes and brows only, mouth barely visible, simple shading, transparent background* |
| `sophia_surprised.png` | реакция на «слишком много знаешь» | *same girl, slightly widened eyes, subtle surprised look, pastel-goth, transparent background* |
| `sophia_embarrassed.png` | смущение, когда замечают арт | *same girl, head slightly turned, faint blush, eyes looking away, shy body language* |
| `sophia_hopeful.png` | хорошая арка, доверие | *same girl, soft hopeful smile in eyes, relaxed shoulders, warm teal and lavender light* |
| `sophia_tired.png` | выгорание, тяжёлый день | *same girl, dark circles under eyes, messy hair, slouched posture, exhausted but still standing* |
| `sophia_phone.png` | сцены с телефоном | *same girl in cafe uniform, holding smartphone at chest, screen light on face, neutral/serious* |
| `sophia_cafe_apron.png` | рабочий образ | *same girl in cafe apron with small «Night Drip» logo, hair tied slightly differently* |

### 2.2 Leo

ID в коде: `leo` (см. `game/characters.rpy`, `game/dialogue/leo.rpy`).

**Уже есть:**

- `leo_neutral.png`
- `leo_worried.png`

**Нужно добавить:**

| Файл | Привязка | Промпт |
|------|----------|--------|
| `leo_happy.png` | редкие тёплые моменты | *pastel-goth anime boy, messy light brown hair, tired grey eyes but soft small smile, long dark coat, transparent background* |
| `leo_sad.png` | провалы, плохие исходы | *same boy, eyes down, shoulders slightly hunched, subtle sadness* |
| `leo_angry.png` | когда давят на работу/сон | *same boy, sharper eyes, tense jawline (без яркого рта), closed-off posture* |
| `leo_surprised.png` | узнаёт, что его не осуждают | *same boy, lifted brows, eyes slightly widened, mild surprise* |
| `leo_casual_no_coat.png` | вне работы | *same boy without long coat, simple hoodie, hands in pockets* |
| `leo_coffee_cup.png` | сцены в кафе | *same boy, holding paper coffee cup with «Night Drip» logo, neutral expression* |

### 2.3 Boss

ID в коде: `boss` (пока только текст и экран телефона; можно добавить спрайт для будущих сцен).

| Файл | Привязка | Промпт |
|------|----------|--------|
| `boss_neutral.png` | диалоги в кафе | *middle-aged person, gender-ambiguous, short dark hair, simple shirt and apron, slightly tired but sharp eyes, pastel-goth style, transparent background* |
| `boss_strict.png` | жёсткие разговоры | *same boss, more strict look, arms crossed, cooler lighting* |
| `boss_soft.png` | тёплые сцены | *same boss, gentle smile, softer posture* |

### 2.4 Student (student_debt)

ID в данных: `student_debt` (`characters_registry.json`, `stalking.rpy`).

| Файл | Привязка | Промпт |
|------|----------|--------|
| `student_neutral.png` | базовые сцены | *young student, hoodie, backpack, messy hair, dark circles, pastel-goth anime style, transparent background* |
| `student_worried.png` | разговоры о деньгах | *same student, more anxious expression, hands gripping backpack straps* |
| `student_relief.png` | хороший исход (работа в кафе) | *same student in cafe apron, small relieved smile* |

### 2.5 Artist

ID: `artist` (см. registry).

| Файл | Привязка | Промпт |
|------|----------|--------|
| `artist_neutral.png` | базовые сцены | *young adult with paint-stained clothes, short colored hair, sketchbook under arm, pastel-goth style* |
| `artist_happy.png` | когда его арт вешают на стену | *same person smiling, holding framed artwork* |
| `artist_doubt.png` | сомнения, бэд-энд | *same, looking down at sketchbook, hunched shoulders* |

### 2.6 Runaway, Old_man, Influencer, Couple и др.

По каждому персонажу из `characters_registry.json` нужен минимум набор:

- `id_neutral.png`
- `id_happy.png`
- `id_sad_or_worried.png`

Плюс 1–2 спец-эмоции по арке. Всего по доп. персонажам (runaway, old_man, influencer, пару людей из couple) легко набрать ещё **30–40** спрайтов.

### 2.7 Кот

Сейчас кот реализован через `Transform("ch/cat.png", ...)`. Можно добавить отдельные файлы:

| Файл | Привязка | Промпт |
|------|----------|--------|
| `cat_calm.png` | tension низкий | *small black cat sitting calmly, curled tail, eyes half-closed, pastel-goth style, transparent background* |
| `cat_alert.png` | tension средний | *same cat, ears up, eyes wide, slightly arched back* |
| `cat_hiding.png` | tension высокий | *same cat partly hidden under counter or table shadow, only eyes visible* |

---

## 3. Кафе: оверлеи и предметы (≈20 ассетов)

> Папка: `game/bg/overlays/` или просто `game/bg/` с отдельными файлами.  
> В коде будут добавляться поверх `bg cafe_*` по флагам `cafe_modifiers`.

| Файл | Флаг / событие | Промпт |
|------|----------------|--------|
| `cafe_poster_barista.png` | `poster_barista_wanted` | *poster «barista wanted» on cafe wall, handwritten style, pastel colors, transparent PNG to overlay on wall* |
| `cafe_artist_work.png` | `artist_work_on_wall` | *framed artwork on wall, style similar to artist’s character, bright accent, transparent PNG* |
| `cafe_empty_frame.png` | `empty_frame` | *empty frame or torn poster area, visible tape marks, transparent PNG* |
| `cafe_silhouette_window.png` | `silhouette_at_window` | *dark human silhouettes outside window, slightly blurred by rain, transparent overlay* |
| `cafe_broken_mug.png` | `broken_mug` | *broken coffee mug shards on floor near bar, small detail, transparent PNG* |
| `cafe_flowers_sophia.png` | `flowers_sophia` | *small vase with flowers on counter, pastel colors, transparent PNG* |
| `cafe_two_tables_split.png` | `two_tables_split` | *subtle change in table arrangement: two tables slightly separated, transparent overlay* |

Плюс мелкие детали (15+ штук): доп. плакаты, лампочки, книги, наклейки — можно добавлять по мере роста кафе.

---

## 4. Браузер (сталкинг) — страницы и UI (≈30–40 ассетов)

### 4.1 Скриншоты страниц (связаны с `STALKING_PAGES` в `stalking.rpy`)

> Папка: `game/browser/`  
> Поле `image` в `STALKING_PAGES` уже указывает имена файлов.

| Файл | Связь | Промпт |
|------|-------|--------|
| `sophia_art.png` | keyword `art`, id `sophia_art` | *screenshot-like image of art portfolio page, dark UI, grid of sketches similar to Sophia’s style, highlighted last post text area, no readable real text* |
| `sophia_studio.png` | `freelance`, id `sophia_studio` | *chat log / DM window between ex-colleague and Sophia, UI bubbles, important message highlighted, no real readable names* |
| `leo_work.png` | `work`, id `leo_work` | *job review website page, company logo placeholder, several star ratings, one review box visually highlighted* |
| `leo_sleep.png` | `coffee`, id `leo_sleep` | *forum thread about insomnia, dark mode UI, user avatar, one long post block* |
| `student_debt.png` | `долг`, id `student_debt` | *local bulletin board / social media post about part-time jobs, comments list, warning emoji icon* |
| `influencer_depression.png` | `депрессия`, id `influencer_depression` | *private account feed screenshot, grid of perfect photos but one dark text post in feed* |
| `artist_doubt.png` | `постер`, id `artist_doubt` | *small personal blog post with photo of half-torn poster on cafe wall, comments about «никому не нужно», cozy but melancholic UI* |
| `runaway_husband.png` | `побег`, id `runaway_husband` | *anonymous forum thread about leaving abusive relationship at night, dark UI, highlighted first post, no readable real names* |
| `old_man_wife.png` | `некролог`, id `old_man_wife` | *scanned newspaper archive page with obituary box highlighted, small portrait, rain motif in decorative border, sepia tones* |

В будущем для каждого нового персонажа: минимум 1–2 страницы (ещё +20–30 ассетов).

### 4.2 Аватарки для страниц (маленькие круглые иконки)

> Папка: `game/browser/avatars/` или `game/ui/`.

Эти иконки можно использовать в кружках на экране `browser_stalk` вместо буквы:

| Файл | Связь | Промпт |
|------|-------|--------|
| `avatar_sophia.png` | страницы Софии | *small circular portrait of Sophia in pastel-goth style, minimal detail, transparent background* |
| `avatar_leo.png` | страницы Лео | *small circular portrait of Leo, neutral expression, transparent background* |
| `avatar_student.png` | student_debt | *small circular portrait of student, hoodie, worried eyes* |
| `avatar_artist.png` | artist | *small circular portrait of artist, colored hair, sketchbook hint* |
| `avatar_runaway.png` | runaway | *small circular portrait with partly obscured face, hood up* |
| `avatar_old_man.png` | old_man | *small circular portrait of elderly person with gentle, tired look* |
| `avatar_influencer.png` | influencer | *small circular portrait, perfect makeup but tired eyes* |

### 4.3 UI браузера / телефона / мини-игры

Можно сделать отдельные декоративные элементы (иконки, рамки), но Ren'Py уже тянет UI из стилей. Если хочется визуальной глубины:

| Файл | Использование | Промпт |
|------|---------------|--------|
| `ui_phone_frame.png` | рамка вокруг экрана `phone_boss_morning` | *modern smartphone frame, dark mode, minimal bezels, transparent inside* |
| `ui_browser_frame.png` | фон для `browser_stalk` | *browser window chrome: tabs bar, address bar, dark mode, transparent center* |
| `ui_button_neon.png` | кнопки меню | *rounded neon button, mint outline, dark fill, transparent* |
| `ui_icon_search.png` | кнопка «Искать» | *small magnifying glass icon, pastel mint* |
| `ui_icon_notification.png` | уведомления | *small bell icon, pastel lavender* |

---

## 5. Интерфейс игры и мини-игры (доп. ассеты, 20+)

> Пока всё реализовано стилями Ren'Py. Ассеты ниже — опциональны, но помогут довести до «витринного» уровня.

Примеры:

- стрелка/индикатор «нажми, чтобы продолжить» в диалоговом окне;
- иконки для quick_menu (история, пропуск, авто, сохранить, загрузить, настройки);
- отдельные арты для экрана мини-игры (кофеварка, кнопки, зерна кофе);
- логотип игры `logo_nightdrip.png` для главного меню и иконки.

Отдельно для главного меню под референс:

| Файл | ID | Промпт |
|------|----|--------|
| `main_menu_room.jpg` | `image bg main_menu` | *cozy desk by rainy window at night, laptop open with visual novel menu on screen, steaming coffee cups, open sketchbook, black cat lying on cushion in foreground, pastel-goth color palette, no text overlay* |

---

## 6. Куда что класть и как это связано с кодом

- **Фоны (BG):** `game/bg/*.jpg|png`  
  - объявляются в `game/characters.rpy`, используются через `scene bg <id>` в `script.rpy` и диалогах;
- **Персонажи (CH):** `game/ch/*.png`  
  - объявляются в `game/characters.rpy`, используются в `show <id> <emotion> at nd_right_slide/nd_left_slide`;
- **Браузер:** `game/browser/*.png`  
  - указываются в поле `"image"` в `STALKING_PAGES` (`stalking.rpy`), в будущем можно добавить показ в экране `browser_stalk`;
- **Кафе-оверлеи:** `game/bg/overlays/*.png` или рядом с фонами  
  - привязываются к флагам `cafe_modifiers` в `definitions.rpy` и используются условно в сценах кафе;
- **UI:** `game/ui/*.png` или `game/gui/`  
  - подключаются через стили/скрины (`screens.rpy`, `gui.rpy`).

После добавления новых спрайтов:

1. Объявить их в `game/characters.rpy` (или соответствующем .rpy, если это не персонаж).  
2. Если это фон — начать использовать его через `scene bg ...` в нужных label'ах.  
3. Если это сторис/страница сталкинга — добавить запись в `STALKING_PAGES` (или в JSON) и логику в диалогах.  
4. Если это оверлей кафе — подвесить на флаг в `cafe_modifiers` и показывать условно.

С таким набором по фонам (40+), спрайтам (80+), браузерным страницам (20+), cafe‑оверлеям и UI легко набрать **150–200 ассетов** под первую версию, а код уже готов к масштабированию (см. `docs/CONCEPT_DEEP.md`, `docs/CONTENT_PIPELINE.md`, `docs/ARCHITECTURE.md`).
