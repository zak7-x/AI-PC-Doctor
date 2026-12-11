
import pandas as pd

DATASET_URL = (
    "hf://datasets/benjaminmacklin/IT_Support_V2/"
    "Mack_training_data .jsonl"
)

df = pd.read_json(DATASET_URL, lines=True)

print("COLUMNS:")
print(df.columns.tolist())

print("\nFIRST RECORD:")
print(df.iloc[0].to_dict())

print("\nSECOND RECORD:")
print(df.iloc[1].to_dict())
