# Customer Churn Card Prediction

This project predicts whether a customer is likely to **churn (leave the service)** based on customer and card-related information.  
It uses a **machine learning model** and provides a **web interface** for real-time predictions.

---

## 📌 Features
- Machine learning model for churn prediction
- Flask-based web application
- Simple user interface for input and prediction
- Pre-trained model included (`model.pkl`)
- CSV output for predictions

---

## 🛠️ Technologies Used
- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML, CSS

---

## 📂 Project Structure
```
Customer-Churn-Card-Prediction/
│
├── app.py
├── model.pkl
├── predictions.csv
├── static/
│   └── style.css
├── templates/
│   └── index.html
└── README.md
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/manchavenkatasaigocharan-rgb/Customer-Churn-Card-Prediction.git
cd Customer-Churn-Card-Prediction
```

### 2️⃣ Install dependencies
```bash
pip install flask pandas numpy scikit-learn
```

### 3️⃣ Run the application
```bash
python app.py
```

### 4️⃣ Open in browser
```
http://127.0.0.1:5000/
```

---

## 📊 Model Details
- Output:
  - `1` → Customer likely to churn
  - `0` → Customer likely to stay

---

## 📌 Use Case
- Banking and financial services
- Customer retention analysis
- Credit card churn prediction

---

## 👤 Author
**Manchavenkata Saigocharan**  
GitHub: https://github.com/manchavenkatasaigocharan-rgb
