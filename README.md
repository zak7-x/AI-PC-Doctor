# AI PC Doctor

### AI-Powered Computer Troubleshooting and Diagnostic System

AI PC Doctor is an intelligent computer troubleshooting system developed using Python, Artificial Intelligence, and Machine Learning. It is designed to help users identify, understand, and investigate common Windows computer problems.

The system combines Artificial Neural Networks (ANN), Natural Language Processing (NLP), similarity-based information retrieval, Windows error-code detection, and Optical Character Recognition (OCR) to analyse technical issues and provide relevant diagnostic information.

---

## Key Features

### 1. AI Diagnosis

Users can describe their computer problems using natural language.

The diagnosis engine combines two approaches:

- **Artificial Neural Network (ANN):** Predicts the category of the reported computer problem.
- **TF-IDF and Cosine Similarity:** Searches for similar technical problems in the support dataset and retrieves their associated responses.

The system displays the predicted problem category, classification probability, and similar support cases.

### 2. Windows Error Code Detection

Users can enter a Windows error code to retrieve relevant information.

The feature:
- Searches a locally stored Windows error-code dataset.
- Identifies matching error codes.
- Displays available descriptions, severity information, and other relevant details.

### 3. Screenshot Analysis

Users can submit screenshots containing computer errors.

The screenshot analysis feature:
- Uses OpenCV for image processing.
- Uses Tesseract OCR to extract text from images.
- Returns the extracted text for further investigation.

---

## Artificial Intelligence and Machine Learning

AI PC Doctor uses two main machine-learning approaches.

### Artificial Neural Network (ANN)

The ANN is developed using TensorFlow and Keras.

Its architecture includes:
- Input features generated using TF-IDF.
- Dense layers with ReLU activation.
- Dropout layers to help reduce overfitting.
- A Softmax output layer for multiclass classification.

The network classifies computer problems into eight categories:

1. Network Issues
2. Windows Issues
3. Outlook Issues
4. Microsoft Teams Issues
5. Driver Failures
6. Device Support
7. Security and Identity Issues
8. Performance Issues

**Model evaluation:**

- Test accuracy: **94.12%**
- Evaluation dataset: 1,940 held-out examples.

### TF-IDF and Cosine Similarity

The system also uses information retrieval to find support cases similar to a user's description.

- TF-IDF converts text into numerical feature representations.
- Cosine similarity measures the similarity between problem descriptions.
- The system retrieves relevant examples and their associated support responses.

This approach complements the ANN by providing related support information rather than relying only on category predictions.

---

## Datasets

AI PC Doctor uses two separate datasets.

### 1. IT Support V2 Dataset

**Source:** [IT Support V2 – Hugging Face](https://huggingface.co/datasets/benjaminmacklin/IT_Support_V2)

This dataset contains IT support conversations and is used for:

- Training the Artificial Neural Network.
- Building the TF-IDF representation.
- Retrieving similar technical problems using cosine similarity.

### 2. Windows Error Codes Dataset

**File:** `DATASETS/error-codes-en.csv`

This dataset is included locally in the project repository.

It is used by the Windows error-code detection feature to identify error codes and retrieve their associated information, including descriptions and severity where available.

The two datasets serve different purposes: one supports AI-based problem diagnosis, while the other supports Windows error-code lookup.

---
# **Development Status**

**<badge>In Development</badge>**

AI PC Doctor is an ongoing project that is still being improved and developed. New features, performance improvements, and refinements to the existing AI models and diagnostic capabilities are being explored.

The current version represents the initial implementation of the system. Further updates will focus on improving diagnostic accuracy, enhancing the user interface, expanding troubleshooting capabilities, and making the overall experience more reliable and user-friendly.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| TensorFlow | Deep learning framework |
| Keras | Neural network development |
| Scikit-learn | Machine learning and text processing |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| OpenCV | Image processing |
| Tesseract OCR | Text extraction from screenshots |
| Joblib | Saving and loading trained models |
| Git | Version control |
| GitHub | Source code hosting |

---

## Project Structure

```text
AI_PC_DOCTOR/
│
├── ai/
│   ├── train_ann.py
│   ├── train_model.py
│   └── text_classifier.py
│
├── DATASETS/
│   └── error-codes-en.csv
│
├── diagnosis/
│   ├── diagnosis_engine.py
│   └── error_codes.py
│
├── image_processing/
│   └── screenshot_reader.py
│
├── interface/
│   ├── dashboard.py
│   └── styles.py
│
├── models/
│   ├── ann_preprocessing.pkl
│   ├── pc_doctor_ann.keras
│   ├── pc_doctor_model.pkl
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/zak7-x/AI-PC-Doctor.git
```

### 2. Navigate to the project directory

```bash
cd AI-PC-Doctor
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install the required libraries

```bash
pip install -r models/requirements.txt
```

### 6. Install Tesseract OCR

Install Tesseract OCR for Windows.

Make sure its executable path is correctly configured in:

`image_processing/screenshot_reader.py`

### 7. Run the application

Run the Python entry-point file configured for the application.

---

## Model Files

The trained models and preprocessing files are stored in the `models/` directory.

| File | Description |
|---|---|
| `pc_doctor_ann.keras` | Trained Artificial Neural Network |
| `ann_preprocessing.pkl` | ANN text vectorizer and label encoder |
| `pc_doctor_model.pkl` | TF-IDF retrieval model and support data |

These files allow the application to load its trained models without retraining them every time it starts.

---

## Project Objectives

The main objective of AI PC Doctor is to explore the practical application of Artificial Intelligence and Machine Learning in computer troubleshooting.

The project aims to:

- Apply deep learning to technical problem classification.
- Use Natural Language Processing to understand user-described problems.
- Retrieve relevant information from existing technical support cases.
- Automate Windows error-code identification.
- Extract useful information from computer error screenshots.

---

## Limitations

- Predictions depend on the quality and coverage of the training data.
- Similarity-based retrieval may return related but not identical problems.
- OCR accuracy depends on screenshot quality and text readability.
- Suggested troubleshooting responses should be verified before implementation.

AI PC Doctor is intended as a diagnostic and educational support tool. It does not guarantee automatic resolution of computer problems.

---

## Author

**Zakwaan**

Developed as an Artificial Intelligence and Machine Learning project.

**Repository:** [AI PC Doctor – GitHub](https://github.com/zak7-x/AI-PC-Doctor)