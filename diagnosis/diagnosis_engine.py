
import joblib
import numpy as np
import tensorflow as tf

from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity

from diagnosis.error_codes import find_error_code


# =====================================
# FILE LOCATIONS
# =====================================

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

RETRIEVAL_PATH = MODEL_DIR / "pc_doctor_model.pkl"
ANN_PATH = MODEL_DIR / "pc_doctor_ann.keras"
PREPROCESSING_PATH = MODEL_DIR / "ann_preprocessing.pkl"


# =====================================
# LOAD THE AI MODELS
# =====================================

print("Loading AI PC Doctor models...")

retrieval_data = joblib.load(RETRIEVAL_PATH)

vectorizer = retrieval_data["vectorizer"]
retrieval_vectors = retrieval_data["vectors"]
problems = retrieval_data["problems"]
responses = retrieval_data["responses"]

ann = tf.keras.models.load_model(ANN_PATH)

preprocessing_data = joblib.load(PREPROCESSING_PATH)

ann_vectorizer = preprocessing_data["vectorizer"]
encoder = preprocessing_data["encoder"]

print("AI PC Doctor models loaded successfully!")


# =====================================
# WINDOWS ERROR CODE DIAGNOSIS
# =====================================

def diagnose_error_code(error_code):

    return find_error_code(error_code)


# =====================================
# ANN PROBLEM CLASSIFICATION
# =====================================

def classify_problem(description):

    # Convert the description into numerical features
    text_vector = ann_vectorizer.transform([description])

    # Convert to float32
    text_vector = text_vector.astype(np.float32).toarray()

    # Ask the ANN to predict the category
    predictions = ann.predict(text_vector, verbose=0)

    # Find the category with the highest probability
    predicted_index = np.argmax(predictions[0])

    category = encoder.inverse_transform([predicted_index])[0]

    probability = float(predictions[0][predicted_index])

    return {
        "category": category,
        "probability": round(probability * 100, 2)
    }


# =====================================
# TF-IDF SIMILARITY RETRIEVAL
# =====================================


# =====================================
# TF-IDF SIMILARITY RETRIEVAL
# =====================================

def find_similar_problems(description):

    # Convert the user's problem into TF-IDF features
    user_vector = vectorizer.transform([description])

    # Calculate similarity against existing problems
    similarities = cosine_similarity(
        user_vector,
        retrieval_vectors
    )[0]

    # Get the 20 most similar problems for filtering
    best_indices = similarities.argsort()[-20:][::-1]

    results = []
    seen_problems = set()

    # Words that indicate the same general topic
    important_words = {
        "wifi", "wireless", "network", "internet",
        "connection", "disconnecting", "disconnect",
        "laptop", "computer", "windows", "outlook",
        "teams", "driver", "fan", "overheating",
        "slow", "restart", "restarting", "crashing"
    }

    # Extract important words from the user's description
    user_words = set(description.lower().split())

    user_topics = user_words.intersection(important_words)

    for index in best_indices:

        similarity = float(similarities[index])

        response = responses[index].strip()
        similar_problem = problems[index].strip()

        # Ignore weak matches
        if similarity < 0.20:
            continue

        # Ignore category labels instead of actual responses
        if len(response.split()) < 5:
            continue

        # Remove unwanted dataset prefix
        if similar_problem.lower().startswith("mack, "):
            similar_problem = similar_problem[6:]

        # Avoid duplicate problems
        problem_key = similar_problem.lower()

        if problem_key in seen_problems:
            continue

        # Compare important words in both problems
        result_words = set(similar_problem.lower().split())

        matching_words = user_topics.intersection(result_words)

        # Require at least one shared topic word
        if len(user_topics) > 0 and len(matching_words) == 0:
            continue

        seen_problems.add(problem_key)

        results.append({
            "similar_problem": similar_problem,
            "suggested_response": response,
            "similarity": round(similarity * 100, 2)
        })

        # Return a maximum of three results
        if len(results) == 3:
            break

    return results



# =====================================
# COMBINED AI DIAGNOSIS
# =====================================

def diagnose_description(description):

    description = description.strip()

    if not description:
        return {
            "error": "Please describe your computer problem."
        }

    # Step 1: Predict the problem category
    classification = classify_problem(description)

    # Step 2: Retrieve similar problems
    similar_results = find_similar_problems(description)

    # Step 3: Combine both results
    return {
        "category": classification["category"],
        "category_probability": classification["probability"],
        "similar_problems": similar_results
    }
