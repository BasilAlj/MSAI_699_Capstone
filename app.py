# ============================================================
# MSAI-699 Capstone Project — Week 8 Demonstration
# Phishing Email Detection Using Machine Learning
# Student: Basil Aljarih
# University of the Cumberlands
# ============================================================

# Step 06.2 — Import required libraries

import gradio as gr
import joblib
from pathlib import Path
# Step 06.3 — Load the saved model and vectorizer

# Locate the project root directory
BASE_DIR = Path(__file__).resolve().parent

# Locate the models folder
MODELS_DIR = BASE_DIR / "models"

# Load the fitted TF-IDF vectorizer
vectorizer = joblib.load(
    MODELS_DIR / "tfidf_vectorizer.joblib"
)

# Load the trained Logistic Regression model
model = joblib.load(
    MODELS_DIR / "logistic_model.joblib"
)

# Confirm successful loading
print("Vectorizer loaded successfully.")
print("Model loaded successfully.")
# Step 06.4 — Develop the prediction function

def predict_email(email_text):

    # Transform email text into numerical features
    features = vectorizer.transform([email_text])

    # Predict the email class
    prediction = model.predict(features)[0]

    # Convert the numerical class into a readable label
    if prediction == 0:
        return "Legitimate"
    else:
        return "Phishing/Fraud"

# Step 06.4 and 06.5 — Prediction and input safeguards

def predict_email(email_text):

    # Check for empty input
    if not email_text or not email_text.strip():
        return "Invalid input: Please enter email text."

    # Transform email text into numerical features
    features = vectorizer.transform([email_text])

    # Check whether any recognized features exist
    if features.nnz == 0:
        return "Human review required: No recognized features."

    # Predict the email class
    prediction = model.predict(features)[0]

    # Convert the numerical class into a readable label
    if prediction == 0:
        return "Legitimate"
    else:
        return "Phishing/Fraud"


# Test normal email input
print(predict_email(
    "Please attend the meeting tomorrow at 10 AM."
))

# Test empty input
print(predict_email(""))

# Test punctuation-only input
print(predict_email("!!! ??? ..."))
# Step 06.6 — Prepare demonstration examples

email_examples = {
    "01 - Legitimate Email":
        "Please attend the meeting tomorrow at 10 AM.",

    "02 - Phishing Email":
        "Your account has been suspended. Click the link "
        "below to verify your password immediately.",

    "03 - Fraudulent Email":
        "Congratulations! You have won $500,000. "
        "Send your bank details to claim your prize.",

    "04 - Ambiguous Email":
        "Please review your account information.",

    "05 - Punctuation Only":
        "!!! ??? ...",

    "06 - Empty Input":
        ""
}

# Verify the prepared examples
print("Demonstration examples:", len(email_examples))
# Step 06.7A — Verify demonstration examples

for name, email_text in email_examples.items():

    # Obtain the model prediction or safeguard response
    result = predict_email(email_text)

    # Display the example name and result
    print(f"{name}: {result}")
# Step 06.7B — Calculate model probabilities

def predict_probabilities(email_text):

    # Check for empty input
    if not email_text or not email_text.strip():
        return {}

    # Transform email text into numerical features
    features = vectorizer.transform([email_text])

    # Check for recognized features
    if features.nnz == 0:
        return {}

    # Calculate class probabilities
    probabilities = model.predict_proba(features)[0]

    # Return probabilities with readable labels
    return {
        "Legitimate": float(probabilities[0]),
        "Phishing/Fraud": float(probabilities[1])
    }

# Step 08.1B — Format precise probability values

def format_probabilities(email_text):

    # Obtain the model-estimated probabilities
    probabilities = predict_probabilities(email_text)

    # Handle empty or unusable input
    if not probabilities:
        return "Not available — No prediction generated."

    # Format probabilities as percentages
    return (
        f"Legitimate: {probabilities['Legitimate']:.4%}\n"
        f"Phishing/Fraud: {probabilities['Phishing/Fraud']:.4%}"
    )

# Step 08.3B — Generate written result explanations

def explain_result(email_text):

    # Obtain the actual prediction or safeguard response
    result = predict_email(email_text)

    # Explain legitimate classification
    if result == "Legitimate":
        return (
            "The model classified this email as legitimate. "
            "However, this does not guarantee that it is safe."
        )

    # Explain phishing or fraud classification
    elif result == "Phishing/Fraud":
        return (
            "The model detected a potential threat. "
            "Human verification is recommended."
        )

    # Explain invalid input
    elif result.startswith("Invalid input"):
        return (
            "No email content was provided. "
            "No prediction was generated."
        )

    # Explain input with no recognized features
    else:
        return (
            "The email contains no recognized text features. "
            "Human review is required."
        )
# Test probability outputs for all examples
for name, email_text in email_examples.items():
    print(name, predict_probabilities(email_text))
# Step 06.7C — Build the Gradio interface

with gr.Blocks() as demo:

       # Display the project title and student information
    gr.HTML("""
        <div style="text-align: center; padding: 15px;">

            <h1 style="font-size: 30px;">
                Phishing Email Detection Using Machine Learning
            </h1>

            <p style="font-size: 18px;">
                <b>Student:</b> Basil Aljarih
            </p>

            <p style="font-size: 18px;">
                <b>University:</b> University of the Cumberlands
            </p>

            <p style="font-size: 18px;">
                <b>Course:</b> MSAI-699 Capstone Project
            </p>

            <h2 style="font-size: 22px;">
                Week 8 — Model Demonstration
            </h2>

        </div>
    """)

        # Display written demonstration instructions
    gr.HTML("""
        <div style="font-size: 18px; line-height: 1.6;">
            <h3 style="font-size: 22px;">Instructions</h3>
            <ol>
                <li>Select an email example.</li>
                <li>Examine or modify the email content.</li>
                <li>Click Analyze Email.</li>
                <li>Review the prediction and probabilities.</li>
            </ol>
        </div>
    """)

    # Create the example selection menu
    example_selector = gr.Dropdown(
        choices=list(email_examples.keys()),
        label="Select an Email Example",
        value=None
    )

    # Create the email input box
    email_input = gr.Textbox(
      label="Email Content",
      lines=5,
      placeholder="Enter or paste email content here...",
      elem_id="email_content"
    )

    # Create the buttons
    with gr.Row():
        analyze_button = gr.Button(
            "Analyze Email",
            variant="primary"
        )
        clear_button = gr.Button("Clear")

    # Create the prediction output
    prediction_output = gr.Textbox(
        label="Model Prediction",
        interactive=False,
        elem_id="model_prediction"
    )

    # Create the probability output
    probability_output = gr.Label(
      label="Model-Estimated Probabilities",
      elem_id="model_probabilities"
    )

    # Display probabilities with greater precision
    precise_probability_output = gr.Textbox(
        label="Detailed Probability Values",
        lines=2,
        interactive=False
    )
        # Step 08.3A — Display the result explanation

    explanation_output = gr.Textbox(
        label="Result Explanation",
        lines=3,
        interactive=False,
        elem_id="result_explanation"
    )
    # Display the model information and limitations
    gr.Markdown("""
    ### Model Information

    - Feature extraction: Word-level TF-IDF
    - Classifier: Logistic Regression
    - Vocabulary size: 20,000 features

    **Note:** High prediction probability does not guarantee
    correct classification. Emails with no recognized
    features require human review.
    """)
        # Step 06.7D — Connect interface components

    # Step 06.7D — Connect interface components

    # Load the selected example and reset previous results
    example_selector.change(
        fn=lambda name: (
            email_examples.get(name, ""), "", None, "", ""
        ),
        inputs=example_selector,
        outputs=[
            email_input,
            prediction_output,
            probability_output,
            precise_probability_output,
            explanation_output
        ]
    )

    # Connect the Analyze button to the prediction functions
    analyze_button.click(
        fn=lambda text: (
            predict_email(text),
            predict_probabilities(text) or None,
            format_probabilities(text),
            explain_result(text)
        ),
        inputs=email_input,
        outputs=[
            prediction_output,
            probability_output,
            precise_probability_output,
            explanation_output
        ]
    )

    # Connect the Clear button to reset the interface
    clear_button.click(
        fn=lambda: (None, "", "", None, "", ""),
        inputs=None,
        outputs=[
            example_selector,
            email_input,
            prediction_output,
            probability_output,
            precise_probability_output,
            explanation_output
        ]
    )
# Step 06.8 — Launch the Gradio application locally

custom_css = """
#email_content textarea {
    font-size: 18px !important;
}

#model_prediction textarea,
#model_prediction input {
    font-size: 22px !important;
    font-weight: bold !important;
}
"""

if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        share=False,
        inbrowser=True,
        css=custom_css
    )