from flask import Flask, render_template, request
import pickle
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)

# Load the trained model
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

# CSV file to store predictions
DATA_FILE = 'predictions.csv'

def save_prediction(input_data, result):
    input_data['result'] = result
    input_data['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    df = pd.DataFrame([input_data])
    if os.path.exists(DATA_FILE):
        df.to_csv(DATA_FILE, mode='a', header=False, index=False)
    else:
        df.to_csv(DATA_FILE, index=False)

def load_all_predictions():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None

    if request.method == 'POST':
        form_data = request.form

        # Capture input
        input_data = {
            'Customer_Age': int(form_data['Customer_Age']),
            'Dependent_count': int(form_data['Dependent_count']),
            'Months_on_book': int(form_data['Months_on_book']),
            'Total_Relationship_Count': int(form_data['Total_Relationship_Count']),
            'Months_Inactive_12_mon': int(form_data['Months_Inactive_12_mon']),
            'Contacts_Count_12_mon': int(form_data['Contacts_Count_12_mon']),
            'Total_Revolving_Bal': int(form_data['Total_Revolving_Bal']),
            'Avg_Open_To_Buy': int(form_data['Avg_Open_To_Buy']),
            'Total_Amt_Chng_Q4_Q1': float(form_data['Total_Amt_Chng_Q4_Q1']),
            'Total_Trans_Amt': int(form_data['Total_Trans_Amt']),
            'Total_Trans_Ct': int(form_data['Total_Trans_Ct']),
            'Total_Ct_Chng_Q4_Q1': float(form_data['Total_Ct_Chng_Q4_Q1']),
            'Avg_Utilization_Ratio': float(form_data['Avg_Utilization_Ratio']),
            'Gender': form_data['Gender'],
            'Marital_Status': form_data['Marital_Status'],
            'Education_Level': form_data['Education_Level'],
        }

        # One-hot encoding
        encoded = {
            'Customer_Age': input_data['Customer_Age'],
            'Dependent_count': input_data['Dependent_count'],
            'Months_on_book': input_data['Months_on_book'],
            'Total_Relationship_Count': input_data['Total_Relationship_Count'],
            'Months_Inactive_12_mon': input_data['Months_Inactive_12_mon'],
            'Contacts_Count_12_mon': input_data['Contacts_Count_12_mon'],
            'Total_Revolving_Bal': input_data['Total_Revolving_Bal'],
            'Avg_Open_To_Buy': input_data['Avg_Open_To_Buy'],
            'Total_Amt_Chng_Q4_Q1': input_data['Total_Amt_Chng_Q4_Q1'],
            'Total_Trans_Amt': input_data['Total_Trans_Amt'],
            'Total_Trans_Ct': input_data['Total_Trans_Ct'],
            'Total_Ct_Chng_Q4_Q1': input_data['Total_Ct_Chng_Q4_Q1'],
            'Avg_Utilization_Ratio': input_data['Avg_Utilization_Ratio'],
            'Gender_F': int(input_data['Gender'] == 'F'),
            'Gender_M': int(input_data['Gender'] == 'M'),
            'Marital_Status_Divorced': int(input_data['Marital_Status'] == 'Divorced'),
            'Marital_Status_Married': int(input_data['Marital_Status'] == 'Married'),
            'Marital_Status_Single': int(input_data['Marital_Status'] == 'Single'),
            'Marital_Status_Unknown': int(input_data['Marital_Status'] == 'Unknown'),
            'Education_Level_College': int(input_data['Education_Level'] == 'College'),
            'Education_Level_Doctorate': int(input_data['Education_Level'] == 'Doctorate'),
            'Education_Level_Graduate': int(input_data['Education_Level'] == 'Graduate'),
        }

        # Prediction
        df = pd.DataFrame([encoded])
        result = model.predict(df)[0]
        result_text = 'exit' if result == 1 else 'stay'
        prediction = "❌ Customer likely to exit." if result == 1 else "✅ Customer likely to stay."

        # Save to CSV
        save_prediction(input_data, result_text)

    # Load all for dashboard
    all_data = load_all_predictions()

    churn_data = {'stay': 0, 'exit': 0}
    education_data = {'College': 0, 'Doctorate': 0, 'Graduate': 0}
    age_group_data = {"less than 25": 0, "25-34": 0, "35-44": 0, "45-54": 0, "55+": 0}

    if not all_data.empty:
        churn_data = {
            'stay': (all_data['result'] == 'stay').sum(),
            'exit': (all_data['result'] == 'exit').sum()
        }

        for level in education_data:
            education_data[level] = (all_data['Education_Level'] == level).sum()

        all_data['Age_Group'] = pd.cut(
            all_data['Customer_Age'],
            bins=[0, 25, 35, 45, 55, 100],
            labels=["<25", "25-34", "35-44", "45-54", "55+"]
        )
        age_group_data = all_data['Age_Group'].value_counts().sort_index().to_dict()

    return render_template("index.html",
                           prediction=prediction,
                           churn_data=churn_data,
                           education_data=education_data,
                           age_group_data=age_group_data)

if __name__ == '__main__':
    app.run(debug=True)
