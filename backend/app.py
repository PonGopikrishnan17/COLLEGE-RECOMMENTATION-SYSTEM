from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load trained model
model = pickle.load(open("../model/model.pkl", "rb"))

# College cutoffs dict
COLLEGE_CUTOFFS = {
    "Anna University": 190,
    "PSG College": 180,
    "CIT": 170,
    "Kumaraguru College": 160,
    "Sri Krishna College": 150,
    "Bannari Amman Institute": 140,
    "Sona College": 130,
    "Local College": 0
}

# Rule-based college assign
def assign_college(cutoff):
    if cutoff > 190:
        return "Anna University"
    elif cutoff > 180:
        return "PSG College"
    elif cutoff > 170:
        return "CIT"
    elif cutoff > 160:
        return "Kumaraguru College"
    elif cutoff > 150:
        return "Sri Krishna College"
    elif cutoff > 140:
        return "Bannari Amman Institute"
    elif cutoff > 130:
        return "Sona College"
    else:
        return "Local College"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    math = float(data['math'])
    physics = float(data['physics'])
    chemistry = float(data['chemistry'])
    caste = data['caste']

    # Calculate cutoff
    cutoff = math + (physics + chemistry) / 2

    # Caste bonus
    bonus = 0
    if caste == "BC":
        bonus = 5
    elif caste == "MBC":
        bonus = 10
    elif caste == "SC":
        bonus = 15
    elif caste == "ST":
        bonus = 20

    final_cutoff = cutoff + bonus

    # ML prediction
    features = np.array([[math, physics, chemistry, final_cutoff]])
    predicted_college = model.predict(features)[0]

    # Rule-based suggestion
    suggested_college = assign_college(final_cutoff)

    result = {
        "cutoff": cutoff,
        "final_cutoff": final_cutoff,
        "predicted_college": predicted_college,
        "suggested_college": suggested_college
    }

    # Interested college eligibility (optional)
    interested_college = data.get('interested_college', '')
    if interested_college in COLLEGE_CUTOFFS:
        required = COLLEGE_CUTOFFS[interested_college]
        eligible = final_cutoff >= required
        result["eligible"] = eligible
        result["required_cutoff"] = required
        result["eligibility_message"] = f"You are {'eligible ✅' if eligible else 'not eligible ❌'} for {interested_college} (required: {required})"

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
