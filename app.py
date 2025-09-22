from flask import Flask, request, render_template, jsonify
import pandas as pd
import joblib
import numpy as np

app = Flask(__name__)

# Load the trained model and scaler
model = joblib.load('model (1).pkl')
scaler = joblib.load('scalar (1).pkl')

# Home route - simple form
@app.route('/')
def home():
    return render_template('index.html')

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get data from form
        if request.form:
            data = {
    'hour_of_day': int(request.form['hour_of_day']),
    'Weekdaysort': int(request.form['Weekdaysort']),
    'Monthsort': int(request.form['Monthsort']),
    'coffee_name_Americano with Milk': 1 if request.form.get('coffee_name_Americano with Milk') == 'on' else 0,
    'coffee_name_Cappuccino': 1 if request.form.get('coffee_name_Cappuccino') == 'on' else 0,
    'coffee_name_Cocoa': 1 if request.form.get('coffee_name_Cocoa') == 'on' else 0,
    'coffee_name_Cortado': 1 if request.form.get('coffee_name_Cortado') == 'on' else 0,
    'coffee_name_Espresso': 1 if request.form.get('coffee_name_Espresso') == 'on' else 0,
    'coffee_name_Hot Chocolate': 1 if request.form.get('coffee_name_Hot Chocolate') == 'on' else 0,
    'coffee_name_Latte': 1 if request.form.get('coffee_name_Latte') == 'on' else 0,
    'Time_of_Day_Morning': 1 if request.form.get('Time_of_Day_Morning') == 'on' else 0,
    'Time_of_Day_Night': 1 if request.form.get('Time_of_Day_Night') == 'on' else 0
}

        # Or JSON input
        elif request.json:
            data = request.json
        else:
            return jsonify({'error': 'No input data provided'}), 400

        input_df = pd.DataFrame([data])

        # Predict
        prediction = model.predict(input_df)[0]
        return render_template('index.html', prediction_text=f'Predicted Sales: {prediction:.2f}')
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == "__main__":
    app.run(debug=True)