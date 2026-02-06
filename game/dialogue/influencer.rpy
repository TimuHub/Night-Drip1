# Night Drip — Диалоги инфлюенсерки (influencer)

label dialogue_influencer_day2:
    scene bg cafe_evening with Dissolve(0.35)
    show mc at nd_left_slide
    $ who_inf = "Инфлюенсер"

    show influencer neutral at nd_right_slide
    "{who_inf}" "Ещё один «кафе-фото для сторис». Люди обожают, когда за окном льёт."

    if knows_about.get("influencer_depression", False):
        menu:
            "Осторожно дать понять, что здесь можно быть неидеальной":
                $ nd_set_trust("influencer", 8)
                mc "Здесь можно сидеть без камеры. Даже просто пить кофе и молчать."
                "{who_inf}" "Это угроза моему бренду. Но... звучит заманчиво."
                $ nd_set_outcome("influencer", "improvement")
                $ nd_after_good_outcome("influencer")
            "Жёстко ткнуть в контраст «сторис vs реальность»":
                $ nd_set_trust("influencer", -15)
                mc "Столько улыбающихся кружек в ленте. Интересно, хоть одна из них настоящая?"
                "{who_inf}" "Ты сейчас про кофе или про меня? Знаешь что, давай просто счёт."
                $ nd_set_outcome("influencer", "worse")
                $ nd_after_bad_outcome("influencer")
            "Играть в «никаких проблем»":
                $ nd_set_trust("influencer", 0)
                mc "Главное — хороший ракурс. Остальное не так важно."
                "{who_inf}" "Наконец‑то кто‑то понимает мой труд."
    else:
        menu:
            "Пошутить про бесконечные сторис":
                $ nd_set_trust("influencer", 3)
                mc "Иногда кажется, что весь город существует только для задников в твоих видео."
                "{who_inf}" "По крайней мере кому‑то это поднимает настроение."
            "Спросить, не устала ли она от образа":
                $ nd_set_trust("influencer", 5)
                mc "Не надоедает быть «идеальной» даже ночью?"
                "{who_inf}" "Я... об этом не в сторис говорю."

    return

