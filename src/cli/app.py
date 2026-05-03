
from src.core.data_loader import load_nutrition_data
from src.core.reporting import build_text_report
from src.core.analytics import filter_by_goal, filter_by_meal_type, filter_by_date_range
from src.core.charts import plot_calories_by_meal_type, plot_calories_by_goal

def show_menu():
    print("\n=== Nutrition Analytics Project ===")
    print("1 - Show full nutrition report")
    print("2 - Show report for one goal")
    print("3 - Show report for one meal type")
    print("4 - Plot calories by meal type")
    print("5 - Plot calories by goal")
    print("6 - Show report for date range")
    print("0 - Exit")

def main():
    print("Loading data...")
    df = load_nutrition_data()
    print(f"Loaded {len(df)} records")

    while True:
        show_menu()
        choice = input("Enter action number: ").strip()

        if choice == "1":
            print(build_text_report(df))

        elif choice == "2":
            goal = input("Enter goal (weight_loss/maintenance/muscle_gain): ").strip()
            filtered = filter_by_goal(df, goal)
            if len(filtered) == 0:
                print("No rows for this goal.")
            else:
                print(build_text_report(filtered))

        elif choice == "3":
            meal_type = input("Enter meal type (breakfast/lunch/dinner/snack): ").strip()
            filtered = filter_by_meal_type(df, meal_type)
            if len(filtered) == 0:
                print("No rows for this meal type.")
            else:
                print(build_text_report(filtered))

        elif choice == "4":
            plot_calories_by_meal_type(df)

        elif choice == "5":
            plot_calories_by_goal(df)

        elif choice == "6":
            print("Enter dates in format YYYY-MM-DD")
            start = input("Start date: ").strip()
            end = input("End date: ").strip()
            filtered = filter_by_date_range(df, start, end)
            if len(filtered) == 0:
                print(f"No rows for date range: {start} to {end}")
            else:
                print(build_text_report(filtered))

        elif choice == "0":
            print("Program finished.")
            break

        else:
            print("Unknown command.")

if __name__ == "__main__":
    main()
## Объяснение модуля app.py

# Этот файл реализует простое консольное приложение для работы с данными о питании.

# ### Импорты

# - `load_nutrition_data` — загружает данные из CSV или другого источника
# - `build_text_report` — создаёт текстовый отчёт
# - `filter_by_goal`, `filter_by_meal_type` — фильтруют данные по цели или типу приёма пищи
# - `plot_calories_by_meal_type`, `plot_calories_by_goal` — рисуют графики

# ### Функция `show_menu()`

# Показывает пользователю меню с командами:

# - `1` — полный текстовый отчёт
# - `2` — отчёт для одной цели
# - `3` — отчёт для одного типа приёма пищи
# - `4` — график калорий по типам еды
# - `5` — график калорий по целям
# - `0` — выход

# ### Функция `main()`

# 1. Загружает данные в `df`.
# 2. Входит в бесконечный цикл:
#    - показывает меню
#    - считывает выбор пользователя
# 3. В зависимости от выбора выполняет действие:
#    - `1` — печатает полный отчёт `build_text_report(df)`
#    - `2` — спрашивает цель, фильтрует `df` и показывает отчёт для этой цели
#    - `3` — спрашивает тип приёма пищи, фильтрует `df` и показывает отчёт
#    - `4` — показывает график калорий по типам приёма пищи
#    - `5` — показывает график калорий по целям
#    - `0` — завершает программу
#    - иначе — выводит, что команда неизвестна

# ### Итог

# Этот модуль служит интерфейсом между пользователем и аналитикой:
# - загружает данные,
# - показывает меню,
# - принимает команды,
# - выводит отчёты и графики.