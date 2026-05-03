import pandas as pd

def load_nutrition_data(filename="data/nutrition_data.csv"):
    return pd.read_csv(filename, parse_dates=["meal_date"])
