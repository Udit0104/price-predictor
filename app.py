import streamlit as st
import os
from model import predict_price, train_and_save

st.set_page_config(page_title="2nd Hand Electronics Price Predictor", page_icon="💻")

st.title("💻 2nd Hand Electronics Price Predictor")
st.write("Fill in the details below to get an estimated resale price.")

# Train model if not already trained
if not os.path.exists('model.pkl'):
    with st.spinner("Training model..."):
        train_and_save()

# Input form
col1, col2 = st.columns(2)

with col1:
    category = st.selectbox("Category", ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Camera'])
    brand = st.selectbox("Brand", ['Apple', 'Samsung', 'Sony', 'Dell', 'HP', 'Lenovo', 'Other'])

with col2:
    condition = st.selectbox("Condition", ['Like New', 'Good', 'Fair', 'Poor'])
    age_months = st.slider("Age (months)", min_value=1, max_value=60, value=12)

if st.button("Predict Price", type="primary"):
    try:
        price = predict_price(category, brand, condition, age_months)
        st.success(f"### Estimated Price: **₹{price:,.0f}**")

        # Show some context
        st.info(
            f"A {age_months}-month-old {brand} {category} "
            f"in **{condition}** condition is estimated at **₹{price:,.0f}**."
        )
    except Exception as e:
        st.error(f"Error: {e}. Try restarting the app.")

st.markdown("---")
st.caption("Built with Python, scikit-learn & Streamlit | College AI Assignment")
