from src.core.analytics import (
    total_meals,
    total_calories,
    average_calories,
    calories_by_meal_type,
    calories_by_goal,
    top_products_by_calories,
)

from src.core.analytics import (
    total_meals,
    total_calories,
    average_calories,
    calories_by_meal_type,
    calories_by_goal,
    top_products_by_calories,
    avg_calories_by_meal_type,  # ← добавить эту строку
)

def build_text_report(df):
    lines = []
    lines.append("=== NUTRITION ANALYTICS REPORT ===")
    lines.append(f"Total meals: {total_meals(df)}")
    lines.append(f"Total calories: {total_calories(df)}")
    lines.append(f"Average calories per meal: {average_calories(df)}")
    lines.append("")
    lines.append("Calories by meal type:")
    for _, row in calories_by_meal_type(df).iterrows():
        lines.append(f"- {row['meal_type']}: {round(row['total_calories'], 2)}")
    lines.append("")
    lines.append("Calories by goal:")
    for _, row in calories_by_goal(df).iterrows():
        lines.append(f"- {row['goal']}: {round(row['total_calories'], 2)}")
    lines.append("")