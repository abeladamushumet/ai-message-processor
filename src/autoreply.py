def generate_reply(message: str, category: str, sentiment: str) -> str:
    """
    Generates a professional automatic reply for a customer message
    based on its category and sentiment.

    Parameters:
        message (str): Customer's message text
        category (str): Category predicted (from categorize.py)
        sentiment (str): Sentiment predicted (from sentiment.py)

    Returns:
        str: Auto-generated reply
    """

    base = "Thank you for reaching out to us. "

    if category == "Complaint":
        return base + "We are sorry for the inconvenience. Our team will address this issue promptly."

    if category == "Refund/Return":
        return base + "We understand your request. Please provide your order ID so we can assist with the refund or return."

    if category == "Delivery Question":
        return base + "Your delivery concern is noted. Kindly share your tracking number so we can provide an update."

    if category == "Sales Inquiry":
        return base + "Thank you for your interest. Our sales team will get back to you with the requested information."

    if category == "Account/Technical Issue":
        return base + "We will assist you with your account or technical issue. Please provide more details."

    if category == "Spam":
        return "This message appears to be spam. No action will be taken."

    # General fallback for other categories or neutral messages
    if sentiment == "Negative":
        return base + "We acknowledge your concern and will do our best to assist you."

    if sentiment == "Positive":
        return base + "We appreciate your positive feedback. Thank you!"

    return base + "We will get back to you shortly with more information."
