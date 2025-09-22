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
                'coffee_name_Americano with Milk': int(request.form.get('coffee_name_Americano with Milk', 0)),
                'coffee_name_Cappuccino': int(request.form.get('coffee_name_Cappuccino', 0)),
                'coffee_name_Cocoa': int(request.form.get('coffee_name_Cocoa', 0)),
                'coffee_name_Cortado': int(request.form.get('coffee_name_Cortado', 0)),
                'coffee_name_Espresso': int(request.form.get('coffee_name_Espresso', 0)),
                'coffee_name_Hot Chocolate': int(request.form.get('coffee_name_Hot Chocolate', 0)),
                'coffee_name_Latte': int(request.form.get('coffee_name_Latte', 0)),
                'Time_of_Day_Morning': int(request.form.get('Time_of_Day_Morning', 0)),
                'Time_of_Day_Night': int(request.form.get('Time_of_Day_Night', 0))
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