import requests
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import logging
import markdown  # Import the markdown library

app = Flask(__name__)
CORS(app)  # Enables CORS to allow frontend-backend communication

# Setup logging for debugging
logging.basicConfig(level=logging.DEBUG)

# Replace with your actual Gemini API key
GEMINI_API_KEY = "AIzaSyDXiX3PyulW2SVMtH1OUPgT4_o-MasEAAs"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_precautions', methods=['POST'])
def get_precautions():
    data = request.get_json()
    disease = data.get("disease", "").lower()

    # Log the disease name received
    logging.debug(f"Received disease: {disease}")

    # Constructing the request payload for Gemini AI
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": f"What precautions should be taken for {disease}?"
                    }
                ]
            }
        ]
    }

    headers = {
        "Content-Type": "application/json"
    }

    # Making a request to the Gemini API
    try:
        response = requests.post(
            f"{GEMINI_API_URL}?key={GEMINI_API_KEY}",
            headers=headers,
            json=payload
        )

        # Log the response status and body
        logging.debug(f"Gemini API response status: {response.status_code}")
        logging.debug(f"Gemini API response body: {response.text}")

        if response.status_code == 200:
            # Check if the expected response structure exists
            precautions = response.json().get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "No precautions found.")
        else:
            precautions = "Error fetching precautions. Please try again later."
    except requests.exceptions.RequestException as e:
        # Log any error from the API request
        logging.error(f"Error with the API request: {e}")
        precautions = "Error fetching precautions. Please try again later."

    # Convert the Markdown text to HTML
    precautions_html = markdown.markdown(precautions)

    # Log the precautions message to ensure it's correctly processed
    logging.debug(f"Precautions: {precautions_html}")

    return jsonify({"precautions": precautions_html})

if __name__ == '__main__':
    app.run(debug=True)
