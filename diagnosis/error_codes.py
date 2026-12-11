
import pandas as pd
from pathlib import Path


# =====================================
# DATASET LOCATION
# =====================================

DATASET_PATH = (
    Path(__file__).resolve().parents[1]
    / "datasets"
    / "error-codes-en.csv"
)


# =====================================
# LOAD ERROR CODE DATASET
# =====================================

def load_error_codes():

    if not DATASET_PATH.exists():
        print("Windows error-code dataset not found.")
        return None

    try:
        df = pd.read_csv(DATASET_PATH, dtype=str)
        df = df.fillna("")
        return df

    except Exception as error:
        print("Error loading dataset:", error)
        return None


# =====================================
# FIND WINDOWS ERROR CODE
# =====================================

def find_error_code(error_code):

    df = load_error_codes()

    if df is None:
        return "Unable to load Windows error-code dataset."

    search_code = error_code.strip().upper().replace(" ", "")

    for index, row in df.iterrows():

        for column in df.columns:

            stored_code = str(row[column]).strip().upper().replace(" ", "")

            if stored_code == search_code:

                return row.to_dict()

    return "Error code not found in the dataset."
