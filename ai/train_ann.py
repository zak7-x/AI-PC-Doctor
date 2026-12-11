
import joblib
import re
import numpy as np

from pathlib import Path
from collections import Counter

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, accuracy_score

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Input
from tensorflow.keras.callbacks import EarlyStopping


# =====================================
# FILE LOCATIONS
# =====================================

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

RETRIEVAL_PATH = MODEL_DIR / "pc_doctor_model.pkl"


# =====================================
# LOAD EXISTING DATASET
# =====================================

print("Loading existing dataset...")

data = joblib.load(RETRIEVAL_PATH)

problems = data["problems"]
responses = data["responses"]


# =====================================
# EXTRACT LABELLED EXAMPLES
# =====================================

X = []
y = []

for problem, response in zip(problems, responses):

    response = response.strip()

    if re.fullmatch(r"[a-z][a-z0-9_]*", response):

        # Correct spelling mistakes
        if response == "windows_issues":
            response = "windows_issue"

        elif response == "outloutk_issue":
            response = "outlook_issue"

        X.append(problem)
        y.append(response)


print("Training examples:", len(X))
print("Categories:", Counter(y))


# =====================================
# ENCODE CATEGORY NAMES
# =====================================

encoder = LabelEncoder()

y_encoded = encoder.fit_transform(y)


# =====================================
# SPLIT TRAINING AND TESTING DATA
# =====================================

X_train_text, X_test_text, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.20,
    random_state=42,
    stratify=y_encoded
)


print("\nTraining examples:", len(X_train_text))
print("Testing examples:", len(X_test_text))


# =====================================
# TF-IDF TEXT VECTORIZATION
# =====================================

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    max_features=10000,
    ngram_range=(1, 2)
)

# Learn vocabulary using training data only
X_train = vectorizer.fit_transform(X_train_text)

# Transform testing data using the same vocabulary
X_test = vectorizer.transform(X_test_text)

# Convert to float32 to reduce memory usage
X_train = X_train.astype(np.float32).toarray()
X_test = X_test.astype(np.float32).toarray()


print("Number of features:", X_train.shape[1])


# =====================================
# BUILD ARTIFICIAL NEURAL NETWORK
# =====================================

ann = Sequential([

    Input(shape=(X_train.shape[1],)),

    Dense(256, activation="relu"),
    Dropout(0.3),

    Dense(128, activation="relu"),
    Dropout(0.2),

    Dense(len(encoder.classes_), activation="softmax")

])


# =====================================
# CONFIGURE THE ANN
# =====================================

ann.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)


# =====================================
# EARLY STOPPING
# =====================================

early_stop = EarlyStopping(
    monitor="val_loss",
    patience=3,
    restore_best_weights=True
)


# =====================================
# TRAIN THE ANN
# =====================================

print("\nTraining ANN...")

history = ann.fit(
    X_train,
    y_train,
    epochs=20,
    batch_size=32,
    validation_split=0.2,
    callbacks=[early_stop],
    verbose=1
)


# =====================================
# EVALUATE THE ANN
# =====================================

predictions = ann.predict(X_test)

predicted_classes = np.argmax(predictions, axis=1)

accuracy = accuracy_score(y_test, predicted_classes)


print("\nANN EVALUATION")
print("========================")

print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification report:")

print(classification_report(
    y_test,
    predicted_classes,
    target_names=encoder.classes_
))


# =====================================
# SAVE TRAINED ANN
# =====================================

ann.save(MODEL_DIR / "pc_doctor_ann.keras")

joblib.dump(
    {
        "vectorizer": vectorizer,
        "encoder": encoder
    },
    MODEL_DIR / "ann_preprocessing.pkl"
)


# =====================================
# COMPLETED
# =====================================

print("\n========================")
print("ANN TRAINING COMPLETED")
print("========================")

print("Saved ANN model.")
print("Saved preprocessing objects.")
