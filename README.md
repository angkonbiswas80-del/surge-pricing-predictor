# 🚗 Surge Pricing Predictor

A Machine Learning project that predicts Uber-like dynamic surge pricing
based on time, location, and demand patterns.

---

## 🎯 About The Project

This project uses **200,000 real Uber ride records** to train an ML model
that predicts estimated fare for any given time and location.

---

## ⚙️ Tech Stack

- **Python** — Core language
- **Pandas** — Data processing
- **XGBoost** — ML model
- **Scikit-learn** — Train/test split & evaluation
- **FastAPI** — REST API
- **Uvicorn** — API server
- **Jupyter Notebook** — Data exploration

---

## 📊 Model Performance

| Metric | Value |
|---|---|
| Algorithm | XGBoost Regressor |
| Training Data | 199,999 rides |
| MAE | $5.11 |

---

## 📁 Project Structure
surge-pricing-predictor/
│
├── data/
│   └── uber.csv
├── notebooks/
│   └── Untitled.ipynb
├── model/
│   └── surge_model.pkl
├── api/
│   └── main.py
└── README.md

## 🚀 How To Run

### 1. Install dependencies
pip install pandas scikit-learn xgboost fastapi uvicorn joblib jupyter

### 2. Run the API
cd api
uvicorn main:app --reload

### 3. Open in browser
http://127.0.0.1:8000/docs

---

## 📡 API Usage

POST /predict

Request:
{
  "hour": 23,
  "day_of_week": 4,
  "month": 5,
  "is_weekend": 0,
  "is_rush_hour": 0,
  "pickup_longitude": -73.99,
  "pickup_latitude": 40.73,
  "passenger_count": 2
}

Response:
{
  "predicted_fare": 9.63,
  "surge_multiplier": 0.96,
  "price_level": "Normal 🟢"
}


### 📥 Data Loading


![Data Loading](data_loading.png)



### 🧹 Data Cleaning


![Data Cleaning](data_cleaning.png)



### ⚙️ Feature Engineering


![Feature Engineering](feature_engineering.png)



### 🤖 Model Training (MAE: $5.11)


![Model Training](model_training.png)



### 🌐 API Live


![API Live](api_live.png)



### ✅ API Prediction Result


![API Result](api_result.png)
---

## About Me

Angkon Biswas Swadhin
- Built with Python, XGBoost & FastAPI
- Dataset: Uber Fares Dataset (Kaggle)