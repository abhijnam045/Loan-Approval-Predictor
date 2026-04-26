# Loan Approval Predictor

A simple machine learning web app to predict whether a person's loan will be approved based on details like income, age, loan intent, credit history, etc. This app is built using Python, Flask, scikit-learn, and a lightweight HTML/CSS/JS frontend.

---

## Features

- Interactive loan approval form
- Real-time prediction using a trained machine learning model
- Simple, clean UI
- Backend powered by Flask
- Encoded categorical features with label encoders
- Easily extendable and deployable

---

## Tech Stack

### Frontend:
- HTML
- CSS
- JavaScript

### Backend:
- Python
- Flask
- Pandas
- Scikit-learn

### Machine Learning:
- Decision Tree Classifier
- Label Encoding for categorical features

---

## Project Structure

loan-approval-predictor/
│
├── app.py # Flask backend API
├── train_model.py # Script to train the ML model
├── model.pkl # Trained Decision Tree model
├── encoders.pkl # Saved label encoders
└── loan_data.csv # Training dataset
├── index.html # Main UI
├── style.css # Styling for the form
└── script.js # JS logic to submit form and show result


---

## How It Works

1. User opens the form and fills in the loan and personal details
2. JavaScript collects the data and sends it to the Flask backend (`/predict` route)
3. Flask loads the trained model and encoders, processes the input, and makes a prediction
4. The prediction (approved or rejected) is returned and displayed instantly on the frontend

---

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend

2. Install dependencies:
   ```bash
   pip install flask pandas scikit-learn

3. Train the model (this creates model.pkl and encoders.pkl):
   ```bash
   python train_model.py

4. Start the Flask server:
   ```bash
   python app.py

The server will start at http://127.0.0.1:5000

### Frontend Setup
1. Simply open frontend/index.html in your browser

OR

2. Visit http://127.0.0.1:5000 if Flask is serving the frontend

### Example Inputs
Field	Example
Age	29
Gender	Male
Education	Bachelor
Annual Income	55000
Years of Employment	5
Home Ownership	RENT
Loan Amount	10000
Loan Intent	EDUCATION
Interest Rate	12.5
Loan % of Income	0.18
Credit History Length	4
Credit Score	700
Previous Loan Defaults	No
