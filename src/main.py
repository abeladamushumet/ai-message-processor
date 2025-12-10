from data_loader import load_messages
from categorize import classify_message
from sentiment import analyze_sentiment
from autoreply import generate_reply
import pandas as pd
import os

def run_pipeline(
        csv_path=None,
        output_path=None
):

  
    ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(ROOT_DIR, "data")

    if csv_path is None:
        csv_path = os.path.join(DATA_DIR, "customer_support_tickets.csv")

    if output_path is None:
        output_path = os.path.join(DATA_DIR, "customer_support_results.csv")

    print(f"📂 Using CSV path: {csv_path}")

    # ---- 1️⃣ Load messages ----
    messages, df = load_messages(csv_path)
    print(f"Loaded {len(messages)} messages from dataset.")

    categories = []
    sentiments = []
    replies = []

    # ---- 2️⃣ Process each message ----
    for i, msg in enumerate(messages, start=1):
        category = classify_message(msg)
        sentiment = analyze_sentiment(msg)
        reply = generate_reply(msg, category, sentiment)

        categories.append(category)
        sentiments.append(sentiment)
        replies.append(reply)

        if i <= 5:  # preview first 5
            print(f"\nMessage {i}: {msg}")
            print(f"Category: {category}, Sentiment: {sentiment}")
            print(f"Auto-Reply: {reply}")

    # ---- 3️⃣ Save to dataframe ----
    df["Category"] = categories
    df["Sentiment"] = sentiments
    df["Auto_Reply"] = replies

    # ---- 4️⃣ Export CSV ----
    df.to_csv(output_path, index=False)
    print(f"\n✅ Pipeline complete! Results saved to:\n{output_path}")

if __name__ == "__main__":
    run_pipeline()
