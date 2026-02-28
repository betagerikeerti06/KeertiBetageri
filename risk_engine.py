def calculate_risk(text):

    risk_words = [
        "penalty", "terminate", "liability",
        "breach", "lawsuit", "damages",
        "indemnify", "default", "suspend"
    ]

    score = 0

    for word in risk_words:
        if word in text.lower():
            score += 10

    return min(score, 100)
