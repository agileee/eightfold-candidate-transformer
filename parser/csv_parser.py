import pandas as pd

def parse_csv(file_path):
    df = pd.read_csv(file_path, dtype=str)
    candidate = df.iloc[0].to_dict()
    return candidate