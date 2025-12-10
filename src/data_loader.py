import pandas as pd

def load_messages(
        path="data/customer_support_tickets.csv",
        text_column="Ticket Description"
    ):
    """
    Loads customer support messages from the dataset.

    Parameters:
        path (str): path to CSV file
        text_column (str): column containing customer message text

    Returns:
        messages (list): list of message strings
        df (pd.DataFrame): cleaned dataframe
    """

    # Load the dataset
    df = pd.read_csv(path)

  
    if text_column not in df.columns:
        raise ValueError(
            f"Column '{text_column}' not found. "
            f"Available columns: {list(df.columns)}"
        )

    # Drop rows with missing message text
    df = df.dropna(subset=[text_column])

    # Convert message column to list of strings
    messages = df[text_column].astype(str).tolist()

    return messages, df
