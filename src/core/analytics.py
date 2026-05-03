def total_meals(df):
    return int(len(df))

def total_calories(df):
    return int(df["total_calories"].sum())

def average_calories(df):
    if len(df) == 0:
        return 0
    return round(df["total_calories"].mean(), 2)

def calories_by_meal_type(df):
    result = df.groupby("meal_type", as_index=False)["total_calories"].sum()
    return result.sort_values("total_calories", ascending=False)

def calories_by_goal(df):
    result = df.groupby("goal", as_index=False)["total_calories"].sum()
    return result.sort_values("total_calories", ascending=False)

def top_products_by_calories(df, top_n=5):
    result = df.groupby("product", as_index=False)["total_calories"].sum()
    return result.sort_values("total_calories", ascending=False).head(top_n)

def filter_by_goal(df, goal):
    return df[df["goal"] == goal].copy()

def filter_by_meal_type(df, meal_type):
    return df[df["meal_type"] == meal_type].copy()

def avg_calories_by_meal_type(df):
    """Средние калории по типу приёма пищи"""
    result = df.groupby("meal_type", as_index=False)["total_calories"].mean()
    return result.sort_values("total_calories", ascending=False)


# Этот модуль содержит функции для подсчёта и группировки данных в `DataFrame` с питанием.

# ### Основные функции

# - `total_meals(df)`
#   - Возвращает количество строк в `df`
#   - Это общее число записей / приёмов пищи

# - `total_calories(df)`
#   - Суммирует столбец `total_calories`
#   - Возвращает итоговые калории всех записей

# - `average_calories(df)`
#   - Берёт среднее значение `total_calories`
#   - Округляет до 2 знаков
#   - Если данных нет, возвращает `0`

# ### Группировка

# - `calories_by_meal_type(df)`
#   - Группирует данные по `meal_type`
#   - Суммирует калории в каждой группе
#   - Сортирует результат по убыванию калорий

# - `calories_by_goal(df)`
#   - Группирует по столбцу `goal`
#   - Суммирует калории для каждой цели
#   - Сортирует по убыванию калорий

# - `top_products_by_calories(df, top_n=5)`
#   - Группирует по `product`
#   - Суммирует калории для каждого продукта
#   - Сортирует по убыванию
#   - Возвращает только топ `top_n` продуктов

# ### Фильтрация

# - `filter_by_goal(df, goal)`
#   - Возвращает записи, где `goal` совпадает с указанной целью

# - `filter_by_meal_type(df, meal_type)`
#   - Возвращает записи, где `meal_type` совпадает с указанным типом приёма пищи

# ### Итог

# Модуль не рисует графики и не выводит текст. Он только:
# - считает общее количество и сумму калорий,
# - вычисляет средние значения,
# - группирует калории по типу приёма пищи, по цели и по продуктам,
# - и фильтрует данные по цели или типу еды.

# параметры функции `calories_by_meal_type(df)`:
# `def calories_by_meal_type(df):`

# - `df` — это `DataFrame`, в котором есть столбцы `meal_type` и `total_calories`.

# `result = df.groupby("meal_type", as_index=False)["total_calories"].sum()`

# - `df.groupby("meal_type", as_index=False)` группирует строки по значению в столбце `meal_type`.
# - Параметр `as_index=False` означает: результат должен сохранить `meal_type` как обычный столбец, а не сделать его индексом.
# - `["total_calories"]` выбирает только столбец калорий для дальнейшей обработки.
# - `.sum()` считает сумму `total_calories` в каждой группе `meal_type`.

# `return result.sort_values("total_calories", ascending=False)`

# - `sort_values("total_calories", ascending=False)` сортирует группы по суммарным калориям.
# - `ascending=False` означает: от большего к меньшему.

# Итог: функция возвращает таблицу, где для каждого `meal_type` указана сумма калорий, и строки упорядочены по убыванию этой суммы.