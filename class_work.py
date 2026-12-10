# Приклад 1. class Student з name і grades
print("--- Приклад 1 ---")
class Student1:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

student = Student1("Anna", [10, 11, 12])
print(student.name)
print(student.grades)


# Приклад 2. Створення двох Student
print("\n--- Приклад 2 ---")
class Student2:
    def __init__(self, name):
        self.name = name
        self.grades = []

student1 = Student2("Anna")
student2 = Student2("Ivan")
print(student1.name)
print(student2.name)


# Приклад 3. Метод add_grade()
print("\n--- Приклад 3 ---")
class Student3:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print("Оцінка повинна бути від 1 до 12.")

student = Student3("Anna")
student.add_grade(11)
student.add_grade(15)
print(student.grades)


# Приклад 4. Метод average()
print("\n--- Приклад 4 ---")
class Student4:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

student = Student4("Anna", [10, 11, 12])
print(student.average())


# Приклад 5. Метод info()
print("\n--- Приклад 5 ---")
class Student5:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def info(self):
        print("ПІБ:", self.name)
        print("Оцінки:", self.grades)
        print("Середній:", round(self.average(), 2))

student = Student5("Ivan Petrenko", [8, 10, 11])
student.info()


# Приклад 6, 7, 8, 9. __str__(), список об'єктів, цикл та пошук найкращого
print("\n--- Приклади 6-9 ---")
class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}"

# Приклад 6
student = Student("Olha", [12, 11, 12])
print(student)

# Приклад 7
students = [
    Student("Anna", [10, 11, 12]),
    Student("Ivan", [8, 9, 10]),
    Student("Olha", [12, 12, 11])
]
print("Кількість учнів:", len(students))

# Приклад 8
for s in students:
    print(s.name)
    print(s.grades)

# Приклад 9
best_student = students[0]
for s in students:
    if s.average() > best_student.average():
        best_student = s

print("Найкращий учень:", best_student.name)
print("Середній:", round(best_student.average(), 2))


# Приклади 10, 11, 12. class Product та порівняння зі словником
print("\n--- Приклади 10-12 ---")
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_cost(self):
        return self.price * self.quantity

# Приклад 10
product1 = Product("Keyboard", 1200, 3)
print(product1.name)
print(product1.price)
print(product1.quantity)

# Приклад 11
product2 = Product("Mouse", 650, 4)
print("Загальна вартість:", product2.total_cost())

# Приклад 12
product_dict = {
    "name": "Monitor",
    "price": 7000,
    "quantity": 2
}
dict_total = product_dict["price"] * product_dict["quantity"]

product3 = Product("Monitor", 7000, 2)
print("Словник:", dict_total)
print("Об'єкт:", product3.total_cost())
