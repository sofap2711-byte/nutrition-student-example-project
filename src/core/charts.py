import matplotlib.pyplot as plt
from src.core.analytics import calories_by_meal_type, calories_by_goal

def plot_calories_by_meal_type(df):
    data = calories_by_meal_type(df)
    plt.figure(figsize=(8, 4))
    plt.bar(data["meal_type"], data["total_calories"])
    plt.title("Calories by Meal Type")
    plt.xlabel("Meal Type")
    plt.ylabel("Total Calories")
    plt.tight_layout()
    plt.show()

def plot_calories_by_goal(df):
    data = calories_by_goal(df)
    plt.figure(figsize=(8, 4))
    plt.bar(data["goal"], data["total_calories"])
    plt.title("Calories by Goal")
    plt.xlabel("Goal")
    plt.ylabel("Total Calories")
    plt.tight_layout()
    plt.show()

