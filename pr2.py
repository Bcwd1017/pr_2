# === 1. Створення змінних різних типів ===
string_var = "Hello, Python!"       # рядок
integer_var = 42                    # ціле число
float_var = 3.14                    # число з плаваючою комою
bool_var = True                     # булеве значення
list_var = [1, 2, 3, 4]             # список
dict_var = {"name": "Max", "age": 20}  # словник
tuple_var = (10, 20, 30)            # кортеж
none_var = None                     # значення None

print("1. Змінні різних типів:")
print(string_var, integer_var, float_var, bool_var, list_var, dict_var, tuple_var, none_var)
print("-" * 50)


# === 2. Використання операторів порівняння ===
print("2. Порівняння різних типів:")
print(5 > 3)                        # True
print("abc" == "ABC")               # False
print(True == 1)                    # True, бо True = 1
print([1, 2] == [1, 2])             # True
print((1, 2) != (2, 1))             # True
print({"a": 1} == {"a": 1})         # True
print("-" * 50)


# === 3. Робота з рядками ===
num_str = 125
num_str = str(num_str)              # переведення числа в рядок
print("3.1 num_str:", num_str, type(num_str))

message = 'Hi, my name is Python!'
message = message.replace('y', '0').replace('i', '1')
print("3.2 message після replace:", message)

split_test = 'This is a split test'
split_list = split_test.split(' ')   # розділяємо по пробілах
string_join = ' '.join(split_list)   # об’єднуємо назад у рядок
print("3.3 string_join:", string_join)

print("3.4 Довжина string_join:", len(string_join))
print("-" * 50)


# === 4. Робота зі списками ===
list_append = [1, 2, 3]
list_append.append(4)
list_append.append(5)
print("4.1 list_append:", list_append)

list_extend = [4, 5, 6]
list_extend.extend([7, 8, 9])
print("4.2 list_extend:", list_extend)

print("4.3 Індекс елемента 6 у list_extend:", list_extend.index(6))
print("4.4 Довжина list_append:", len(list_append))
print("-" * 50)


# === 5. Робота зі словниками ===
dict_test = {'car': 'Toyota', 'price': 4900, 'where': 'EU'}
print("5.1 Дані з ключів car та where:", dict_test['car'], dict_test['where'])

print("5.2 Ключі:", dict_test.keys())
print("5.2 Значення:", dict_test.values())

print("5.3 Пари ключ-значення:", dict_test.items())
