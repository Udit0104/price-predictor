import pandas as pd
import numpy as np

def get_dataset():
    np.random.seed(42)
    n = 300

    categories = ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Camera']
    brands = ['Apple', 'Samsung', 'Sony', 'Dell', 'HP', 'Lenovo', 'Other']
    conditions = ['Like New', 'Good', 'Fair', 'Poor']

    # Base prices per category (in INR)
    base_prices = {
        'Laptop': 65000, 'Smartphone': 50000, 'Tablet': 33000,
        'Headphones': 12000, 'Camera': 40000
    }
    brand_multiplier = {
        'Apple': 1.4, 'Samsung': 1.2, 'Sony': 1.2,
        'Dell': 1.0, 'HP': 0.9, 'Lenovo': 0.95, 'Other': 0.7
    }
    condition_multiplier = {
        'Like New': 0.85, 'Good': 0.65, 'Fair': 0.45, 'Poor': 0.25
    }

    data = []
    for _ in range(n):
        cat = np.random.choice(categories)
        brand = np.random.choice(brands)
        condition = np.random.choice(conditions)
        age = np.random.randint(1, 60)  # months old

        price = (
            base_prices[cat]
            * brand_multiplier[brand]
            * condition_multiplier[condition]
            * (1 - age * 0.005)  # depreciation
            * np.random.uniform(0.9, 1.1)  # noise
        )
        price = max(500, round(price, 2))

        data.append({
            'category': cat,
            'brand': brand,
            'condition': condition,
            'age_months': age,
            'price': price
        })

    return pd.DataFrame(data)
