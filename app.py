from flask import Flask, request, jsonify, render_template
import joblib

app = Flask(__name__)

# Load our pre-trained model and vocabulary
model = joblib.load('spam_model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

# Route for the home page
@app.route('/')
def home():
    return render_template('index.html')

# API Route to handle the prediction
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    message = data.get('message', '')
    
    if not message:
        return jsonify({'error': 'No message provided'}), 400

    # Transform the text and predict
    transformed_msg = vectorizer.transform([message])
    prediction = model.predict(transformed_msg)[0]
    
    # Return the result as JSON
    return jsonify({
        'message': message,
        'prediction': prediction.upper()
    })

if __name__ == '__main__':
    app.run(debug=True)