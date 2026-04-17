import pickle
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from data import get_dataset

def train_and_save():
    df = get_dataset()

    # Encode categorical columns
    encoders = {}
    for col in ['category', 'brand', 'condition']:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    X = df.drop('price', axis=1)
    y = df['price']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print(f"MAE:  ₹{mean_absolute_error(y_test, preds):.2f}")
    print(f"R²:   {r2_score(y_test, preds):.3f}")

    with open('model.pkl', 'wb') as f:
        pickle.dump({'model': model, 'encoders': encoders}, f)

    print("Model saved to model.pkl")

def load_model():
    with open('model.pkl', 'rb') as f:
        return pickle.load(f)

def predict_price(category, brand, condition, age_months):
    data = load_model()
    model = data['model']
    encoders = data['encoders']

    input_df = pd.DataFrame([{
        'category': encoders['category'].transform([category])[0],
        'brand': encoders['brand'].transform([brand])[0],
        'condition': encoders['condition'].transform([condition])[0],
        'age_months': age_months
    }])

    return round(model.predict(input_df)[0], 2)

if __name__ == '__main__':
    train_and_save()
