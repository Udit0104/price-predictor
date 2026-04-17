# 💻 2nd Hand Electronics Price Predictor

A machine learning web app that predicts the resale price of second-hand electronic items in Indian Rupees (₹). Built with Python, scikit-learn, and Streamlit.

---

## 📁 Project Structure

```
price-predictor/
├── app.py            # Streamlit web interface
├── model.py          # ML model training and prediction
├── data.py           # Synthetic dataset generation
└── requirements.txt  # Python dependencies
```

---

## 🚀 How to Run

**1. Install dependencies**
```bash
pip install -r requirements.txt
```

**2. Start the app**
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`. The model trains automatically on first launch.

---

## 🧠 How It Works

### Dataset
Since no real dataset is used, a synthetic dataset of 300 electronics records is generated with realistic pricing logic based on:
- Category (Laptop, Smartphone, Tablet, Headphones, Camera)
- Brand (Apple, Samsung, Sony, Dell, HP, Lenovo, Other)
- Condition (Like New, Good, Fair, Poor)
- Age in months (1–60)

### Price Formula
```
price = base_price × brand_multiplier × condition_multiplier × depreciation × noise
```

### ML Model
- Algorithm: Random Forest Regressor (100 trees)
- Task: Regression (predicting a continuous price value)
- Evaluation: MAE (Mean Absolute Error) and R² score
- Persistence: Trained model is saved as `model.pkl` using pickle

---

## 🖥️ Features

- Select device category, brand, and condition
- Adjust age using a slider (1–60 months)
- Get an instant predicted resale price in ₹
- Clean and simple web UI

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| scikit-learn | Random Forest model, Label Encoding |
| pandas | Data handling |
| numpy | Data generation |
| Streamlit | Web UI |

---

## 📊 ML Concepts Used

- Supervised Learning
- Regression
- Feature Engineering
- Label Encoding
- Train/Test Split
- Model Persistence (pickle)

---

## 📌 Note

This project uses a synthetically generated dataset for demonstration purposes. For production use, replace `data.py` with a real-world dataset.

---

*College PDP Assignment Project*
