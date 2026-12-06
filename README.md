# Phishing Email Detection Using Machine Learning

## 1. Project Information

- Student: Basil Aljarih
- University: University of the Cumberlands
- Program: Master of Science in Artificial Intelligence
- Course: MSAI-699 Capstone Project
- Instructor: Dr. Gamini Bulumulle
- Date: December 2026

## 2. Project Overview

This project develops a machine learning model to detect
phishing and fraudulent emails using word-level TF-IDF
and Logistic Regression.

The project includes dataset exploration, data preparation,
model development, optimization, evaluation, explainability,
and an interactive Gradio demonstration.

## 3. Research Objectives

- Detect phishing and fraudulent emails.
- Reduce missed threats and false alarms.
- Evaluate model performance and reliability.
- Investigate classification errors and model limitations.
- Demonstrate the trained model through a graphical interface.

## 4. Dataset Information

The final modeling dataset contains 24,748 email records.

| Dataset | Records |
|---|---:|
| Training | 17,323 |
| Validation | 3,712 |
| Testing | 3,713 |
| Total | 24,748 |

The candidate datasets include Enron, SpamAssassin,
Nazario, and Nigerian Fraud email collections.

The original datasets and generated CSV files are excluded
from this repository pending redistribution review.

The demonstration application does not require the
datasets because the trained model and fitted vectorizer
are saved separately.

Full reproduction of the research experiments requires
access to the original datasets and dataset splits.

## 5. Final Model Configuration

### TF-IDF Vectorizer

- Maximum features: 20,000
- Minimum document frequency: 2
- N-gram range: (1, 1)

### Logistic Regression

- C: 100
- Class weight: balanced
- Maximum iterations: 1,000
- Random state: 42

### Classification Labels

- Class 0: Legitimate
- Class 1: Phishing/Fraud

## 6. Final Model Performance

| Evaluation Metric | Result |
|---|---:|
| Test accuracy | 99.62% |
| Precision | 99.31% |
| Recall | 98.77% |
| F1-score | 99.04% |
| Cross-validation mean accuracy | 99.55% |

### Test Confusion Matrix

| | Predicted Legitimate | Predicted Phishing/Fraud |
|---|---:|---:|
| Actual Legitimate | 2,978 | 5 |
| Actual Phishing/Fraud | 9 | 721 |

These results reflect the research test dataset and
do not guarantee equivalent performance on new datasets.

## 7. Repository Structure

```text
MSAI_699_Capstone/
├── data/
├── models/
│   ├── logistic_model.joblib
│   └── tfidf_vectorizer.joblib
├── app.py
├── Candidate_Datasets_Exploration.ipynb
├── Week2_Dataset_Exploration.ipynb
├── Week4_Model_Optimization.ipynb
├── Week6_Testing_Evaluation.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

The Week 3 baseline notebook is located inside
the data/candidate_datasets directory.

## 8. Environment Setup

The project was developed and tested using Python 3.12.0
on Windows.

### Create a virtual environment

```powershell
python -m venv .venv
```

### Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install the required libraries

```powershell
python -m pip install -r requirements.txt
```

### Verify dependency consistency

```powershell
python -m pip check
```

## 9. Run the Gradio Application

From the project root directory, execute:

```powershell
python app.py
```

The application runs locally and opens in the browser.

Default local address:

http://127.0.0.1:7860

The application must remain running in the terminal
while using the browser interface.

No model retraining is required.

### Demonstration Cases

1. Legitimate email
2. Phishing email
3. Fraudulent email
4. Ambiguous email
5. Punctuation-only input
6. Empty input

The application displays the predicted class,
model-estimated probabilities, detailed probability
values, and written result explanations.

## 10. Limitations and Responsible Use

- High prediction probability does not guarantee
  correct classification.
- Ambiguous emails may require additional context.
- Inputs without recognized text features require
  human review.
- Empty inputs are rejected without classification.
- Further evaluation on independent datasets is needed.
- The application is a research prototype and should
  not replace professional cybersecurity controls.

The demonstration runs locally with public sharing
disabled.

## 11. Academic Purpose

This private repository was prepared for the
MSAI-699 Capstone Project at the University of
the Cumberlands for academic evaluation.