# Night Drip — Custom Screens
# Say, Main Menu, Quick Menu, Phone, Minigame, Browser

default phone_messages_shown = 0

# --- SAY (диалог): окно + имя + текст (обязательные id: window, who, what) ---
screen say(who, what):
    window id "window" style "say_window":
        vbox:
            spacing 8
            if who:
                window id "namebox" style "say_namebox":
                    text who id "who" style "say_label"
            text what id "what" style "say_dialogue"
    use quick_menu

# --- MAIN MENU ---
screen main_menu():
    tag menu
    # Фон: статичный арт +, при наличии, зацикленное видео поверх
    add "bg main_menu"
    add "main_menu_video"

    # Логотип и кнопки внизу справа, поверх фона/видео
    vbox:
        xalign 0.9
        yalign 0.7
        spacing 18
        add "logo_nightdrip"
        textbutton _("START GAME"):
            style "choice_button"
            text_style "choice_button_text"
            xalign 0.5
            action Start()

    vbox:
        xalign 0.9
        yalign 0.93
        spacing 10
        hbox:
            spacing 40
            textbutton _("SETTINGS") action ShowMenu("preferences") style "quick_button" text_style "quick_button_text"
            textbutton _("CREDITS") action ShowMenu("about") style "quick_button" text_style "quick_button_text"
        text "v[config.version]" style "main_menu_version" xalign 1.0

# --- QUICK MENU (в игре) ---
screen quick_menu():
    hbox xalign 0.5 yalign 1.0 yoffset -8 spacing 16:
        textbutton _("История") action ShowMenu("history") style "quick_button" text_style "quick_button_text"
        textbutton _("Пропуск") action Skip() style "quick_button" text_style "quick_button_text"
        textbutton _("Авто") action Preference("auto-forward", "toggle") style "quick_button" text_style "quick_button_text"
        textbutton _("Сохранить") action ShowMenu("save") style "quick_button" text_style "quick_button_text"
        textbutton _("Загрузить") action ShowMenu("load") style "quick_button" text_style "quick_button_text"
        textbutton _("Настройки") action ShowMenu("preferences") style "quick_button" text_style "quick_button_text"

# --- GAME MENU (пауза) ---
screen game_menu(title):
    tag menu
    add "#1a202ccc"
    frame style "main_menu_frame" xalign 0.5 yalign 0.5:
        vbox spacing 20 xalign 0.5:
            text title style "say_label" xalign 0.5
            null height 16
            use quick_menu_inside

screen quick_menu_inside():
    vbox spacing 12 xalign 0.5:
        textbutton _("Продолжить") action Return() style "choice_button" text_style "choice_button_text"
        textbutton _("Сохранить") action ShowMenu("save") style "choice_button" text_style "choice_button_text"
        textbutton _("Загрузить") action ShowMenu("load") style "choice_button" text_style "choice_button_text"
        textbutton _("Настройки") action ShowMenu("preferences") style "choice_button" text_style "choice_button_text"
        textbutton _("Главное меню") action MainMenu() style "choice_button" text_style "choice_button_text"

# --- SAVE / LOAD (минимальные слоты) ---
screen save():
    tag menu
    use game_menu(_("Сохранить"))
    vbox xalign 0.5 yalign 0.55 spacing 14:
        for i in range(1, 6):
            textbutton _("Слот %s") % i action FileSave(i) style "choice_button" text_style "choice_button_text"

screen load():
    tag menu
    use game_menu(_("Загрузить"))
    vbox xalign 0.5 yalign 0.55 spacing 14:
        for i in range(1, 6):
            textbutton _("Слот %s") % i action FileLoad(i) style "choice_button" text_style "choice_button_text"

# --- PREFERENCES ---
screen preferences():
    tag menu
    use game_menu(_("Настройки"))
    vbox xalign 0.5 yalign 0.55 spacing 16:
        null height 20
        text _("Скорость текста") style "say_label"
        bar value Preference("text speed") range 20 100 style "slider" xsize 400
        text _("Громкость музыки") style "say_label"
        bar value Preference("music volume") style "slider" xsize 400
        text _("Громкость звука") style "say_label"
        bar value Preference("sound volume") style "slider" xsize 400

# --- HISTORY ---
screen history():
    tag menu
    add "#1a202cee"
    frame style "say_window" xalign 0.5 yalign 0.5 xsize 900:
        viewport:
            scrollbars "vertical"
            mousewheel True
            vbox spacing 12:
                for h in _history_list:
                    if h.who:
                        text h.who style "say_label" size 22
                    text h.what style "say_dialogue" size 24
                null height 20
        textbutton _("Назад") action Return() style "choice_button" text_style "choice_button_text" xalign 0.5 yalign 1.0 yoffset 8
default brew_score = 0
default brew_time_left = 5

# --- PHONE: Boss morning ---
screen phone_boss_morning():
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        xsize 400
        ysize 700
        background "#1a202c"
        padding (20, 20)
        vbox:
            spacing 10
            text "Boss" size 24 color "#81e6d9"
            null height 20
            text "Where are you? Shift started 10 mins ago!" size 20 color "#e2e8f0" xalign 0.0
            text "06:30" size 14 color "#718096"
            null height 10
            text "Last warning." size 20 color "#e2e8f0" xalign 0.0
            text "06:31" size 14 color "#718096"
            null height 40
            text "Reply:" size 18 color "#a0aec0"
            textbutton "Sorry, running late!":
                action [Function(nd_set_trust, "boss", 5), Return()]
                text_style "choice_button_text"
            textbutton "I quit.":
                action [Function(nd_set_trust, "boss", -100), Return()]
                text_style "choice_button_text"
            textbutton "(Ignore)":
                action [Function(nd_set_trust, "boss", 0), Return()]
                text_style "choice_button_text"

# --- MINIGAME: Brew coffee (tap) ---
screen minigame_brew():
    default brew_score = 0
    default brew_time_left = 5
    timer 1.0 repeat True action If(brew_time_left > 0, SetScreenVariable("brew_time_left", brew_time_left - 1), Return())
    frame:
        xalign 0.5
        yalign 0.5
        xsize 600
        ysize 500
        background "#2d3748"
        vbox:
            xalign 0.5
            spacing 20
            text "BREW THE COFFEE!" size 36 color "#81e6d9" xalign 0.5
            text "TAP RAPIDLY!" size 24 color "#f687b3" xalign 0.5
            null height 20
            textbutton "TAP":
                xalign 0.5
                action SetScreenVariable("brew_score", brew_score + 10)
                text_size 32
                text_color "#1a202c"
                background "#81e6d9"
                hover_background "#f687b3"
            text "Score: [brew_score]" size 28 color "#e2e8f0" xalign 0.5
            text "Time: [brew_time_left]s" size 28 color "#e2e8f0" xalign 0.5

# --- BROWSER (stalking): cozy UI «фейкового интернета» ---
screen browser_stalk():
    modal True

    # Полупрозрачный фон поверх комнаты
    add "#00000080"

    frame:
        xsize 1100
        ysize 700
        xalign 0.5
        yalign 0.5
        background "#f7fafc"
        padding (24, 24)

        hbox:
            spacing 24

            # Левая колонка: поиск + лента результатов
            vbox:
                spacing 16
                xsize 740

                # Поисковая строка
                frame:
                    background "#e2e8f0"
                    padding (10, 14)
                    xfill True
                    hbox:
                        spacing 10
                        text "🔍" size 22 color "#4a5568" yalign 0.5
                        input:
                            value VariableInputValue("browser_search_input")
                            length 48
                            allow "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789 абвгдеёжзийклмнопрстуфхцчшщъыьэюя#+_"
                            color "#2d3748"
                            size 20
                        null width 12
                        textbutton "Search":
                            background "#f687b3"
                            hover_background "#ed64a6"
                            text_color "#1a202c"
                            padding (8, 16)
                            action Function(nd_do_browser_search)

                # Лента «результатов» (одна страница за раз, но в cozy‑виде)
                frame:
                    background "#edf2f7"
                    padding (10, 10)
                    xfill True
                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        xfill True
                        ysize 520
                        vbox:
                            spacing 16

                            if current_browser_page:
                                # Карточка результата
                                frame:
                                    background "#ffffff"
                                    padding (14, 14)
                                    xfill True
                                    vbox:
                                        spacing 10
                                        hbox:
                                            spacing 12
                                            # Кружок‑аватар: можно позже заменить на реальный спрайт персонажа или иконку страницы
                                            frame:
                                                background "#81e6d9"
                                                xsize 56
                                                ysize 56
                                                align (0.0, 0.0)
                                                text (current_browser_page.get(\"character\", \"?\")[0].upper()) color \"#1a202c\" xalign 0.5 yalign 0.5 size 28
                                            vbox:
                                                spacing 6
                                                text current_browser_page.get(\"title\", \"\") size 20 color \"#2d3748"
                                                text current_browser_page.get(\"body\", \"\") size 18 color \"#4a5568"
                                                if current_browser_page.get(\"warning\"):
                                                    text (\"[!] \" + current_browser_page.get(\"warning\", \"\")) size 16 color \"#f56565"
                                        # REMEMBER‑кнопка
                                        if current_browser_page.get(\"id\") not in remembered_insights:
                                            textbutton \"REMEMBER\":
                                                background \"#81e6d9"
                                                hover_background \"#4fd1c5"
                                                text_color \"#1a202c"
                                                padding (6, 18)
                                                xalign 1.0
                                                action SetField(store, \"remembered_insights\", remembered_insights + [current_browser_page.get(\"id\")])
                                null height 8
                                text \"Прокрути колесиком, чтобы перечитать инсайт.\" size 14 color \"#a0aec0"
                            else:
                                text \"Введи слово, которое запомнил из разговора в кафе — и нажми Search.\" color \"#4a5568\" size 18
                                null height 6
                                text \"Один поиск = одна страница. То, что они не сказали вслух.\" color \"#718096\" size 16
                                null height 12
                                text \"Подсказка: art, freelance, work, coffee (англ.); долг, депрессия (рус.).\" color \"#a0aec0\" size 14

            # Правая колонка: KEY INSIGHTS + кот
            vbox:
                spacing 18
                xsize 260

                frame:
                    background "#e9d8fd"
                    padding (10, 12)
                    xfill True
                    vbox:
                        spacing 8
                        text "KEY INSIGHTS" size 22 color "#322659"
                        text "Слова этой смены:" size 14 color "#553c9a"
                        if remembered_keywords:
                            for kw in remembered_keywords:
                                frame:
                                    background "#ffffff"
                                    padding (6, 8)
                                    xfill True
                                    hbox:
                                        spacing 6
                                        text "+ " + kw size 16 color "#2d3748"
                        else:
                            text "Пока пусто. Слушай гостей внимательнее." size 14 color "#4a5568"

                        null height 8
                        text "REMEMBERED INSIGHTS:" size 14 color "#553c9a"
                        if remembered_insights:
                            for pid in remembered_insights:
                                $ _page = None
                                for _k, _pages in STALKING_PAGES.items():
                                    for _p in _pages:
                                        if _p["id"] == pid:
                                            $ _page = _p
                                            break
                                    if _page:
                                        break
                                if _page:
                                    frame:
                                        background "#ffffff"
                                        padding (4, 6)
                                        xfill True
                                        text _page.get("title", pid) size 13 color "#2d3748"
                        else:
                            text "Пока ничего не закреплено." size 13 color "#4a5568"

                spacer  # отодвигаем кота вниз

                frame:
                    background "#1a202c"
                    padding (10, 10)
                    xfill True
                    vbox:
                        spacing 4
                        text "CAT LOG" size 16 color "#81e6d9"
                        if tension >= 8:
                            text "Кот прячется. Ты заходишь слишком далеко." size 14 color "#f687b3"
                        elif tension >= 5:
                            text "Кот насторожен. Ты знаешь больше, чем должен." size 14 color "#fbd38d"
                        else:
                            text "Кот спокоен. Информация пока не жжёт." size 14 color "#9ae6b4"

        # Нижние кнопки
        hbox:
            xalign 0.5
            yalign 1.0
            yoffset 12
            spacing 20
            textbutton "Закрыть":
                background "#2d3748"
                hover_background "#4a5568"
                text_color "#e2e8f0"
                padding (8, 20)
                action [SetVariable("current_browser_page", None), Return()]
