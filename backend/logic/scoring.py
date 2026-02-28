SCORE_MAP = {
    "Strongly Disagree": 1,
    "Disagree": 2,
    "Neutral": 3,
    "Agree": 4,
    "Strongly Agree": 5
}

def calculate_score(responses):
    total = 0
    for answer in responses.values():
        total += SCORE_MAP.get(answer, 0)
    return total