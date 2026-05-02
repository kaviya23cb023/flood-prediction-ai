from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from model import predict_flood_risk
import os
import google.generativeai as genai

app = Flask(__name__)
CORS(app)

# Configure Gemini API securely using environment variables
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

def generate_ai_recommendation(risk_level):
    """
    Generates an AI recommendation based on the current risk level using Gemini.
    Returns None if the API call fails, allowing the system to use the static fallback.
    """
    try:
        # Check if API key is set
        if not os.environ.get("GEMINI_API_KEY"):
            print("Gemini API Error: GEMINI_API_KEY environment variable not set.")
            return None
            
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = f"""
        You are a flood safety expert.

        Risk Level: {risk_level}

        Give:
        1. Short safety advice
        2. 2 bullet-point preventive actions

        Keep it simple and clear.
        """
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Gemini API Error: {e}")
        return None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json

        if not data:
            return jsonify({"error": "No input data provided"}), 400

        # Get inputs
        location = data.get('location', 'Unknown Area')
        rainfall = data.get('rainfall')
        flood_history = data.get('flood_history')

        # Validation
        if rainfall is None or not flood_history:
            return jsonify({"error": "Missing required fields"}), 400

        try:
            rainfall = float(rainfall)
            if rainfall < 0:
                return jsonify({"error": "Rainfall must be a positive number"}), 400
        except ValueError:
            return jsonify({"error": "Invalid rainfall value"}), 400

        # Prediction
        result = predict_flood_risk(rainfall, flood_history)

        # Call Gemini for AI-generated recommendation
        ai_recommendation = generate_ai_recommendation(result["risk_level"])
        
        # If Gemini succeeded, replace the static recommendation
        if ai_recommendation:
            result["recommendation"] = ai_recommendation

        # Add location to response
        result["location"] = location

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)