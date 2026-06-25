# Задача 1: Проверка квадратного участка
length = 121
width = 100
result = length == width
print(f"Задача 1: {result}")  # False

length = 10
width = 10
result = length == width
print(f"Задача 1 (пример 2): {result}")  # True


# Задача 2: Расчет премии по стажу
def calculate_bonus(salary, work_experience):
    if work_experience < 3:
        return 0
    elif 3 <= work_experience <= 6:
        return salary * 2
    elif 7 <= work_experience <= 15:
        return salary * 5
    else:  # work_experience > 15
        return salary * 10

# Пример 1
salary = 150000
work_experience = 3
result = calculate_bonus(salary, work_experience)
print(f"Задача 2 (пример 1): {result}")  # 300000

# Пример 2
salary = 100000
work_experience = 1
result = calculate_bonus(salary, work_experience)
print(f"Задача 2 (пример 2): {result}")  # 0

# Пример 3
salary = 200000
work_experience = 16
result = calculate_bonus(salary, work_experience)
print(f"Задача 2 (пример 3): {result}")  # 2000000


# Задача 3: Доступные продукты
sales = {
    "laptop": 700,
    "smartphone": 100,
    "headphones": 50,
    "mouse": 20,
    "keyboard": 40
}

affordable_products = [product for product, price in sales.items() if price <= 500]
print(f"Задача 3: {affordable_products}")


# Задача 4: Проверка противоположных списков
def are_opposite(lst_1, lst_2):
    if len(lst_1) != len(lst_2):
        return False
    
    for i in range(len(lst_1)):
        if lst_1[i] == lst_2[i]:
            return False
    
    # Проверяем, что все элементы из lst_1 есть в lst_2 и наоборот
    if sorted(lst_1) != sorted(lst_2):
        return False
    
    return True

lst_1 = ["1", "0", "0", "1"]
lst_2 = ["0", "1", "1", "0"]
result = are_opposite(lst_1, lst_2)
print(f"Задача 4 (пример 1): {result}")  # True

lst_1 = [3, 4]
lst_2 = [4, 3]
result = are_opposite(lst_1, lst_2)
print(f"Задача 4 (пример 2): {result}")  # True

lst_1 = [1, 1]
lst_2 = [2, 2]
result = are_opposite(lst_1, lst_2)
print(f"Задача 4 (пример 3): {result}")  # False


# Задача 5: Проверка диагоналей матрицы
def check_diagonals(m):
    n = len(m)
    main_diagonal = sum(m[i][i] for i in range(n))
    anti_diagonal = sum(m[i][n-1-i] for i in range(n))
    return main_diagonal == anti_diagonal

# Пример 1
m = [[1, 23, 4],
     [3, 2, 1],
     [6, 3, 4]]
result = check_diagonals(m)
print(f"Задача 5 (пример 1): {result}")  # False

# Пример 2
m = [[1, 23, 4],
     [3, 2, 1],
     [1, 3, 4]]
result = check_diagonals(m)
print(f"Задача 5 (пример 2): {result}")  # True


# Задача 6: Сортировка и фильтрация кортежей
input_list = [('Anna', 13), ('Ivan', 20), ('Irina', 23), ('Olga', 25),
              ('Ivan', 30), ('Oleg', 24), ('Olga', 26)]

result = sorted(
    filter(lambda x: x[1] % 5 == 0, input_list),
    key=lambda x: x[1],
    reverse=True
)
print(f"Задача 6: {result}")  # [('Ivan', 30), ('Olga', 25), ('Ivan', 20)]


# Задача 7: Гипотеза Коллатца
def collatz_conjecture(n):
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence

print(f"Задача 7 (пример 1): {collatz_conjecture(8)}")  # [8, 4, 2, 1]
print(f"Задача 7 (пример 2): {collatz_conjecture(3)}")  # [3, 10, 5, 16, 8, 4, 2, 1]