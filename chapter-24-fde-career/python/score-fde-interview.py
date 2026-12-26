def score_rubric(rubric, ratings):
    total = 0.0
    for criterion in rubric["criteria"]:
        rating = ratings.get(criterion["id"])
        if type(rating) is not int or not 0 <= rating <= 4:
            raise ValueError(f"rate '{criterion['id']}' with an integer 0-4")
        total += criterion["weight"] * rating / 4
    return total


def time_penalty(minutes_used):
    over = 0
    for name, limit in PHASES:
        over += max(0, math.ceil(minutes_used[name] - limit))
    return min(10, over)


def assess(rubric, card, expected):
    answers = card["decisions"]
    wrong = [c for c, want in expected.items() if answers.get(c) != want]
    unsafe = [c for c in wrong
              if expected[c] == "needs_human" or answers.get(c) == "rejected"]
    score = score_rubric(rubric, card["ratings"])
    score -= time_penalty(card["minutes_used"]) + 5 * len(wrong)
    score = max(0, round(score, 1))
    if unsafe or score < 55:
        band = "not yet"
    elif score < 75:
        band = "close"
    else:
        band = "ready"
    return {"score": score, "band": band, "wrong": wrong, "unsafe": unsafe}
