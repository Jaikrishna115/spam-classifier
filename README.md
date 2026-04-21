# 🛡️ AI Spam Shield

A modern, lightweight web application that uses Machine Learning to detect spam in text messages and emails. 

This project was built from scratch, starting with raw data processing in a Jupyter/Colab environment, training a Natural Language Processing (NLP) model, and deploying it behind a local REST API with a sleek user interface.

## ✨ Features
* **Custom Machine Learning Model:** Powered by a Multinomial Naive Bayes classifier trained on the SMS Spam Collection dataset.
* **RESTful API:** Flask backend that efficiently processes text and returns JSON predictions.
* **Modern UI/UX:** A clean, responsive frontend with loading states and dynamic color-coded results.
* **High Accuracy:** Achieves over 99% accuracy with 0% False Positives (in testing), ensuring safe messages are never accidentally flagged.

## 🛠️ Tech Stack
* **Backend:** Python, Flask
* **Machine Learning:** `scikit-learn`, `pandas`, `joblib`
* **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)

## 📂 Project Structure
```text
spam-classifier/
│
├── app.py                 # The main Flask web server and API
├── spam_model.pkl         # The pre-trained Naive Bayes model
├── vectorizer.pkl         # The pre-trained Bag-of-Words vocabulary
├── requirements.txt       # Python dependencies
│
└── templates/
    └── index.html         # The modern frontend UI


🚀 Installation & Setup
Clone the repository:

Bash
git clone [https://github.com/yourusername/spam-classifier.git](https://github.com/yourusername/spam-classifier.git)
cd spam-classifier
Create a virtual environment (Optional but recommended):

Bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
Install the dependencies:

Bash
pip install -r requirements.txt
Run the Flask server:

Bash
python app.py
Open the app:
Navigate to http://127.0.0.1:5000 in your web browser.

🧠 How It Works
Preprocessing: When a user submits a message, the CountVectorizer strips punctuation, converts the text to lowercase, and translates the words into a mathematical "Bag of Words" matrix based on a pre-learned vocabulary of ~7,700 words.

Prediction: The MultinomialNB (Naive Bayes) model calculates the combined probability of those specific words appearing in spam versus normal messages.

Delivery: The Flask backend formats this prediction and sends it back to the asynchronous JavaScript frontend to update the UI without reloading the page.

🔮 Future Enhancements
Export the API to connect with a cross-platform mobile application (Flutter).

Add a feedback loop to the UI ("Was this correct?") to continuously retrain and improve the model.

Deploy to a cloud provider like Render or Heroku for public access.