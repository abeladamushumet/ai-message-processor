CATEGORIES = {
    "Complaint": [
        "broken", "not working", "bad", "angry", "upset",
        "issue", "problem", "damaged", "defective",
        "unhappy", "poor service", "poor quality"
    ],

    "Refund/Return": [
        "refund", "return", "money back", "wrong item",
        "cancel", "exchange", "sent back", "replacement"
    ],

    "Sales Inquiry": [
        "price", "cost", "discount", "offer",
        "buy", "purchase", "availability", "in stock"
    ],

    "Delivery Question": [
        "delivery", "shipping", "track", "tracking",
        "where is my order", "arrive", "delay", "late"
    ],

    "Account/Technical Issue": [
        "login", "account", "password", "sign in",
        "technical", "error", "bug", "crash", "not loading"
    ],

    "General Query": [
        "information", "details", "question", "help",
        "support", "assist", "how to"
    ],

    "Spam": [
        "free money", "click here", "winner", "lottery",
        "scam", "prize", "you won", "investment scheme"
    ]
}


def classify_message(message: str) -> str:
    """
    Offline, rule-based classifier.
    Matches message against keyword lists.
    Returns the first matching category or 'General Query'.
    """

    msg = message.lower()

    
    for category, keywords in CATEGORIES.items():
        if any(keyword in msg for keyword in keywords):
            return category

    # Default fallback
    return "General Query"
