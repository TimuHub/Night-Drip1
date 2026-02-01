Шрифты для Night Drip (pastel-goth).

Чтобы включить кастомный шрифт:
1. Скачайте VT323 (Google Fonts): https://fonts.google.com/specimen/VT323
2. Положите VT323-Regular.ttf в эту папку: game/gui/fonts/VT323-Regular.ttf
3. В game/gui.rpy в начале init -1 python: замените
   nd_font = None
   на
   nd_font = "gui/fonts/VT323-Regular.ttf"

После этого весь интерфейс и диалоги будут использовать VT323.
