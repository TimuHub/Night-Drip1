# Night Drip — Диалоги Софии
# Ветки по trust, knows_about, дню. Масштаб: десятки вариантов на персонажа.

# --- День 2+ София (пример ветвления) ---
# Вызывается из script.rpy по условию: day >= 2, "sophia" in schedule[shift_time]
label dialogue_sophia_day2:
    scene bg cafe_day with Dissolve(0.35)
    show sophia neutral at nd_right_slide
    if trust.get("sophia", 0) >= 20 and knows_about.get("sophia_art", False):
        sophia "I... actually started drawing again. Just for me. Don't tell anyone."
        menu:
            "I'm glad.":
                $ nd_set_trust("sophia", 5)
                show sophia happy at nd_right_slide
                sophia "Thanks. This place... it helps. You help."
            "Can I see?":
                $ nd_set_trust("sophia", 10)
                show sophia happy at nd_right_slide
                sophia "Maybe. One day. When I'm not embarrassed."
            "Your secret is safe.":
                $ nd_set_trust("sophia", 5)
                sophia "Yeah. Thanks."
    elif trust.get("sophia", 0) < 0:
        sophia "I don't really want to talk today."
        narrator "She takes her coffee and sits in the corner. You don't push."
    else:
        sophia "Another long night. At least the coffee here is good."
        menu:
            "Rough day?":
                $ nd_set_trust("sophia", 3)
                sophia "Something like that. Freelance is... freelance."
            "Want to talk about it?":
                $ nd_set_trust("sophia", 5)
                sophia "Not really. But thanks for asking."
    return

label dialogue_sophia_day3:
    scene bg cafe_evening with Dissolve(0.35)
    show sophia neutral at nd_right_slide
    if outcome.get("sophia", "locked") == "worse":
        sophia "I’m just here for coffee today. No studio talk. No future talk."
        menu:
            "Respect that.":
                $ nd_set_trust("sophia", 2)
                sophia "Thanks. Maybe one day I’ll want to talk again."
            "Push anyway.":
                $ nd_set_trust("sophia", -10)
                sophia "I said no. Please… just the coffee."
                $ nd_after_dark_choice()
        return
    if trust.get("sophia", 0) >= 35 and knows_about.get("sophia_art", False):
        sophia "I brought something. Don’t make it weird."
        show sophia happy at nd_right_slide
        narrator "Она разворачивает толстую папку с новыми скетчами — не для клиентов, а для себя."
        menu:
            "Look carefully and say nothing.":
                $ nd_set_trust("sophia", 8)
                sophia "You’re one of the few people I don’t feel judged by. That’s… new."
            "Ask if she wants them on the wall.":
                $ nd_set_trust("sophia", 10)
                sophia "On this wall? Maybe. When I’m brave enough to sign them."
                $ nd_set_outcome("sophia", "improvement")
                $ nd_after_good_outcome("sophia")
            "Joke that they’d look good in the studio she left.":
                $ nd_set_trust("sophia", -8)
                show sophia sad at nd_right_slide
                sophia "That’s not funny. Not for me."
                $ nd_after_dark_choice()
        return
    sophia "Some nights feel like reruns. Same playlist, same rain, same customers."
    menu:
        "At least the cat changes moods.":
            $ nd_set_trust("sophia", 3)
            sophia "True. He judges everyone equally."
        "Maybe that’s the point — stability.":
            $ nd_set_trust("sophia", 4)
            sophia "You sound like my therapist. If бы он у меня был."
    return

# --- Заглушки под будущие сцены (романтика, конфликт, исходы) ---
label dialogue_sophia_confession:
    # Открывается при trust >= 40, outcome["sophia"] != "worse"
    scene bg cafe_night
    show sophia sad at nd_right_slide
    sophia "I need to tell you something. I looked you up too. After you... knew things. I was scared."
    menu:
        "I understand.":
            $ nd_set_trust("sophia", 10)
            sophia "We're even, then. Weird way to get close."
        "That's not the same.":
            $ nd_set_trust("sophia", -5)
            sophia "Maybe. Maybe not. I don't know anymore."
    return

label dialogue_sophia_bad_end:
    # Если outcome["sophia"] == "worse" и игрок пытается заговорить
    scene bg cafe_day
    show sophia sad at nd_right_slide
    sophia "I'd rather not. I'll just take my order to go."
    narrator "She doesn't look at you. You don't push."
    return
