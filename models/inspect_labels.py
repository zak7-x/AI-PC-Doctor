
import joblib
import re
from collections import Counter
from pathlib import Path

MODEL_PATH = (
    Path(__file__).resolve().parents[1]
    / "models"
    / "pc_doctor_model.pkl"
)

print("Loading saved dataset...")

model_data = joblib.load(MODEL_PATH)

problems = model_data["problems"]
responses = model_data["responses"]

categories = Counter()
training_examples = []

for problem, response in zip(problems, responses):

    response = response.strip()

    # Identify category labels
    if re.fullmatch(r"[a-z][a-z0-9_]*", response):

        categories[response] += 1

        training_examples.append((problem, response))


print("\nANN DATASET INSPECTION")
print("======================")

print("Total conversations:", len(problems))
print("Category training examples:", len(training_examples))
print("Different categories:", len(categories))

print("\nCATEGORY FREQUENCIES")
print("--------------------")

for category, count in categories.most_common():
    print(category, ":", count)

print("\nSAMPLE TRAINING EXAMPLES")
print("------------------------")

for problem, category in training_examples[:10]:

    print("\nProblem:", problem)
    print("Category:", category)
