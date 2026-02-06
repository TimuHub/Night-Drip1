# Night Drip — Диалоги Лео
# Ветки по trust, knows_about (leo_work, leo_sleep), дню.

# --- День 2+ Лео (пример ветвления) ---
label dialogue_leo_day2:
    scene bg cafe_night with Dissolve(0.35)
    show leo neutral at nd_right_slide
    if knows_about.get("leo_sleep", False) and trust.get("leo", 0) >= 15:
        leo "You didn't ask why I'm here every night. Most people do."
        menu:
            "You don't have to explain.":
                $ nd_set_trust("leo", 10)
                show leo worried at nd_right_slide
                leo "Thanks. That's... rare."
            "I figured you had your reasons.":
                $ nd_set_trust("leo", 5)
                leo "Yeah. I do."
            "Couldn't sleep?":
                $ nd_set_trust("leo", -5)
                show leo worried at nd_right_slide
                leo "How do you—? Never mind. Forget it."
                $ nd_after_dark_choice()
    elif knows_about.get("leo_work", False):
        leo "I quit. Last week. Still coming here. Habit."
        menu:
            "Good for you.":
                $ nd_set_trust("leo", 8)
                leo "We'll see. But yeah. Had to."
            "What now?":
                $ nd_set_trust("leo", 5)
                leo "Don't know yet. Coffee first."
    else:
        leo "Black coffee. Same as always."
        narrator "He doesn't elaborate. You could remember «work» or «coffee» and look later."
    return

label dialogue_leo_day3:
    scene bg cafe_night with Dissolve(0.35)
    show leo neutral at nd_right_slide
    if outcome.get("leo", "locked") == "worse":
        narrator "Leo sits by the window, back turned. He orders, pays, leaves. The space between вырастает с каждой ночью."
        return
    if trust.get("leo", 0) >= 30 and knows_about.get("leo_sleep", False):
        leo "You know that feeling when it’s finally quiet and you’re scared of it?"
        menu:
            "Yeah. Silence is loud.":
                $ nd_set_trust("leo", 8)
                show leo worried at nd_right_slide
                leo "That’s why I come here. The noise is… kinder."
            "You could try sleeping, radical idea.":
                $ nd_set_trust("leo", -5)
                leo "If it was that simple, I’d be home."
                $ nd_after_dark_choice()
            "Offer to close the cafe later so he can stay.":
                $ nd_set_trust("leo", 10)
                leo "Careful. I might get used to that."
        return
    leo "Same order. Same table. Different day."
    menu:
        "Ask if routine helps or hurts.":
            $ nd_set_trust("leo", 4)
            leo "Depends on the night. Today… it keeps me from thinking."
        "Make small talk about coffee instead.":
            $ nd_set_trust("leo", 2)
            leo "At least you don’t burn it. Это уже плюс."
    return

# --- Заглушки: признание, бэд-энд ---
label dialogue_leo_opens_up:
    # trust >= 35, leo_sleep known, не давили
    scene bg cafe_night
    show leo worried at right
    leo "This place is the only one that doesn't ask. So I keep coming. You still don't ask. I... appreciate that."
    $ nd_set_trust("leo", 15)
    return

label dialogue_leo_bad_end:
    # Если давили на «знание» и он ушёл
    scene bg cafe_night
    narrator "Leo doesn't show up for a week. When he does, he sits by the window. Doesn't look at you. Orders. Leaves. The cat hides under the counter."
    $ outcome["leo"] = "worse"
    $ nd_after_bad_outcome("leo")
    return
