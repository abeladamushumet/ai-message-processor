def analyze_sentiment(message: str) -> str:
    """
    Simple offline sentiment analyzer using keyword matching.
    Works without internet and without pretrained models.

    Parameters:
        message (str): Customer message text

    Returns:
        str: "Positive", "Negative", or "Neutral"
    """

    message = message.lower()

    negative_words = [
        "bad", "angry", "upset", "terrible", "poor", "delay",
        "broken", "not working", "problem", "issue", "not happy",
        "unhappy", "disappointed", "frustrated", "late"
    ]

    positive_words = [
        "good", "great", "excellent", "love", "happy",
        "amazing", "satisfied", "perfect", "wonderful"
    ]

    if any(word in message for word in negative_words):
        return "Negative"

    if any(word in message for word in positive_words):
        return "Positive"

    return "Neutral"
