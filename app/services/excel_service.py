import pandas as pd

def load_excel(file_path: str):
    df = pd.read_excel(file_path)

    rows = []
    for _, row in df.iterrows():
        text = ", ".join([f"{col}: {row[col]}" for col in df.columns])
        rows.append(text)

    return rows