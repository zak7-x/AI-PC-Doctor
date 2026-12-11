
import pandas as pd
import joblib
import ast
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer


# Dataset location
DATASET_URL = (
    "hf://datasets/benjaminmacklin/IT_Support_V2/"
    "Mack_training_data .jsonl"
)

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)


print("Loading IT Support dataset...")

df = pd.read_json(DATASET_URL, lines=True)

print("Dataset loaded:", df.shape)


# Extract conversations
problems = []
responses = []

for messages in df["messages"]:

    if isinstance(messages, str):
        try:
            messages = ast.literal_eval(messages)
        except (ValueError, SyntaxError):
            continue

    if not isinstance(messages, list):
        continue

    user_text = ""
    assistant_text = ""

    for message in messages:

        if not isinstance(message, dict):
            continue

        role = message.get("role", "")
        content = message.get("content", "")

        if not isinstance(content, str):
            continue

        if role == "user":
            user_text += " " + content

        elif role == "assistant":
            assistant_text += " " + content

    if user_text.strip() and assistant_text.strip():

        problems.append(user_text.strip())
        responses.append(assistant_text.strip())


print("Usable conversations:", len(problems))


# Convert problems into numerical features
print("Creating TF-IDF vectors...")

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    max_features=30000,
    min_df=2,
    ngram_range=(1, 2)
)

problem_vectors = vectorizer.fit_transform(problems)


# Save everything
model_data = {
    "vectorizer": vectorizer,
    "vectors": problem_vectors,
    "problems": problems,
    "responses": responses
}

model_path = MODEL_DIR / "pc_doctor_model.pkl"

joblib.dump(model_data, model_path, compress=3)

print("\n================================")
print("AI PC DOCTOR MODEL READY")
print("================================")

print("Conversations:", len(problems))
print("Features:", problem_vectors.shape[1])
print("Saved:", model_path)
