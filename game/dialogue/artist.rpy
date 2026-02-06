# Night Drip — Диалоги художника (artist)

# День 2: день, после возможного сталкинга по "artist_doubt"
label dialogue_artist_day2:
    scene bg cafe_day with Dissolve(0.35)
    show mc at nd_left_slide
    $ who_artist = "Художник"

    show artist neutral at nd_right_slide
    if knows_about.get("artist_doubt", False):
        "{who_artist}" "Ты тот бариста, который тогда сказал, что мои скетчи ещё живые?"
        mc "Если это были они, то да."
        menu:
            "Поддержать, не раскрывая, что читал личные посты":
                $ nd_set_trust("artist", 8)
                mc "Я видел, как меняется кафе, когда кто‑то верит в своё. Хотелось бы увидеть твой постер на этой стене."
                "{who_artist}" "Хм. Постер, значит... Ладно. Я попробую ещё раз."
                $ nd_set_outcome("artist", "improvement")
                $ nd_after_good_outcome("artist")
            "Намекнуть, что знаешь про его сомнения":
                $ nd_set_trust("artist", -10)
                mc "Ты ведь почти всё уже стер. Жаль было бы, если это снова случится."
                "{who_artist}" "Ты... откуда знаешь? Ладно. Зря я вообще сюда зашёл."
                $ nd_set_outcome("artist", "worse")
                $ nd_after_bad_outcome("artist")
            "Отмахнуться шуткой":
                $ nd_set_trust("artist", 0)
                mc "Я просто наливаю кофе. Ты сам решишь, что с ним делать."
                "{who_artist}" "С кофе или с рисованием? Ладно, и то и другое."
    else:
        "{who_artist}" "У вас можно просто посидеть и порисовать? Обещаю ничего не разлить."
        menu:
            "Дать тихий уголок и кофе":
                $ nd_set_trust("artist", 5)
                mc "Вон тот стол у окна. Свет хороший, и кот иногда приходит позировать."
                "{who_artist}" "Идеально. Может быть, хоть это получится."
            "Сделать комплимент его скетчбуку":
                $ nd_set_trust("artist", 7)
                mc "Судя по обложке скетчбука, внутри что‑то интересное."
                "{who_artist}" "Пока что — каша из линий. Но спасибо."

    return

