print("=== Завдання 1: Rectangle ===")

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(f"{self.width} × {self.height}: площа = {self.area()}, периметр = {self.perimeter()}")

rect1 = Rectangle(5, 3)
rect2 = Rectangle(10, 4)

rect1.info()
rect2.info()


print("\n=== Завдання 2: Student ===")

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Оцінка {grade} не додається.")

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"

student1 = Student("Ivan Petrenko")
student1.add_grade(10)
student1.add_grade(12)
student1.add_grade(15)
student1.add_grade(9)

print(student1)


print("\n=== Завдання 3: Група учнів ===")

s1 = Student("Anna")
for g in:
    s1.add_grade(g)

s2 = Student("Ivan")
for g in [9, 10, 9.5]:
    s2.add_grade(g)

s3 = Student("Olha")
for g in:
    s3.add_grade(g)

s4 = Student("Maksym")
for g in:
    s4.add_grade(g)

s5 = Student("Daryna")
for g in:
    s5.add_grade(g)

students_group = [s1, s2, s3, s4, s5]

for st in students_group:
    print(f"{st.name} — {st.average():.2f}")

max_avg = max(st.average() for st in students_group)
best_students = [st for st in students_group if st.average() == max_avg]

print("\nНайкращий результат:")
for best in best_students:
    print(f"{best.name} — {best.average():.2f}")


print("\n=== Завдання 4: BankAccount ===")

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"Помилка ({self.owner}): сума поповнення має бути більшою за 0 ({amount}).")
        else:
            self.balance += amount
            print(f"{self.owner}: поповнення +{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Помилка ({self.owner}): сума зняття має бути більшою за 0 ({amount}).")
        elif amount > self.balance:
            print(f"Помилка: недостатньо коштів для -{amount} на рахунку {self.owner}")
        else:
            self.balance -= amount
            print(f"{self.owner}: зняття -{amount}")

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")

acc1 = BankAccount("Ivan", 1000)
acc2 = BankAccount("Olha", 700)

acc1.info()
acc2.info()
print("-" * 25)

acc1.deposit(500)
acc1.withdraw(300)
acc1.withdraw(2000)
acc1.deposit(-50)

acc2.withdraw(200)
acc2.deposit(100)
acc2.withdraw(0)

print("-" * 25)
acc1.info()
acc2.info() 
