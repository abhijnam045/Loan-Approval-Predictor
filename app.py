from flask import Flask, request, jsonify, send_from_directory
import pickle
import pandas as pd
import os
from flask_cors import CORS

# All files are in the same folder as app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load trained model and encoders
model = pickle.load(open(os.path.join(BASE_DIR, "model.pkl"), "rb"))
label_encoders = pickle.load(open(os.path.join(BASE_DIR, "encoders.pkl"), "rb"))

app = Flask(__name__)
CORS(app)

@app.route("/")
def serve_index():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(BASE_DIR, path)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        # Cast numeric fields to float (FormData sends all as strings)
        numeric_fields = [
            "person_age", "person_income", "person_emp_exp",
            "loan_amnt", "loan_int_rate", "loan_percent_income",
            "cb_person_cred_hist_length", "credit_score"
        ]
        for field in numeric_fields:
            if field in data:
                data[field] = float(data[field])

        df = pd.DataFrame([data])

        # Apply label encoders
        for col, le in label_encoders.items():
            if col in df.columns:
                val = df[col].iloc[0]
                if val not in le.classes_:
                    return jsonify({"error": f"Unknown value '{val}' for field '{col}'. Valid: {list(le.classes_)}"}), 400
                df[col] = le.transform(df[col])

        # Enforce exact column order used during training
        FEATURE_ORDER = [
            "person_age", "person_gender", "person_education", "person_income",
            "person_emp_exp", "person_home_ownership", "loan_amnt", "loan_intent",
            "loan_int_rate", "loan_percent_income", "cb_person_cred_hist_length",
            "credit_score", "previous_loan_defaults_on_file"
        ]
        df = df[FEATURE_ORDER].astype(float)

        prediction = model.predict(df)[0]
        prob = model.predict_proba(df)[0]
        confidence = round(float(max(prob)) * 100, 1)

        return jsonify({"prediction": int(prediction), "confidence": confidence})

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
