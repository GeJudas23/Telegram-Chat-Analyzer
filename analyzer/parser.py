import json
import pandas as pd

def load_messages(json_path: str) -> pd.DataFrame:
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    messages = [
        {
            "from": msg.get("from"),
            "text": msg["text"] if isinstance(msg["text"], str) else "",
            "date": msg.get("date")
        }
        for msg in data["messages"]
        if msg["type"] == "message"
    ]

    df = pd.DataFrame(messages)
    df["date"] = pd.to_datetime(df["date"])
    return df
