# ==========================================
class Person:
    def __init__(self, name):
        self.name = name


person = Person("Ivan")
print(person.name)


# ==========================================
class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    pass


class Teacher(Person):
    pass


student = Student("Anna")
teacher = Teacher("Olena")
print(student.name, teacher.name)


# ==========================================
class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group


student = Student("Anna", "IT-10")
print(student.name, student.group)


# ==========================================
class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


person = Person("Ivan")
print(person.info())


# ==========================================
class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


print(Student("Anna", "IT-10").info())
print(Teacher("Olena", "Python").info())


# ==========================================
people = [
    Person("Ivan"),
    Student("Anna", "IT-10"),
    Teacher("Olena", "Python"),
]

for person in people:
    print(person.info())


# ==========================================
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []


teacher = Teacher("Olena", "Python")
course = Course("Основи Python", teacher)
print(course.title, "->", course.teacher.info())


# ==========================================
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)


course = Course("Основи Python", teacher)
course.add_student(Student("Anna", "IT-10"))
course.add_student(Student("Ivan", "IT-10"))
print("Кількість студентів:", len(course.students))


# ==========================================
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True
        return False


course = Course("Основи Python", teacher)
course.add_student(Student("Anna", "IT-10"))
course.add_student(Student("Ivan", "IT-10"))

print("Видалено Ivan:", course.remove_student("Ivan"))
print("Видалено Oleh:", course.remove_student("Oleh"))


# ==========================================
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None


course = Course("Основи Python", teacher)
course.add_student(Student("Anna", "IT-10"))

student = course.find_student("Anna")
if student:
    print(student.info())
else:
    print("Учня не знайдено.")


# ==========================================
class StudentWithGrades(Student):
    def __init__(self, name, group, grades=None):
        super().__init__(name, group)
        self.grades = grades if grades is not None else []

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)


class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def average_rating(self):
        if len(self.students) == 0:
            return 0

        total = 0
        for student in self.students:
            total += student.average()

        return total / len(self.students)


course = Course("Основи Python", teacher)
course.add_student(StudentWithGrades("Anna", "IT-10", [10, 12, 11]))
course.add_student(StudentWithGrades("Ivan", "IT-10", [8, 9, 10]))
print(f"Середній рейтинг курсу: {course.average_rating():.2f}")


# ==========================================
class CourseMenu(Course):
    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None

    def show_students(self):
        if not self.students:
            print("Список студентів порожній.")
        else:
            for student in self.students:
                print(student.info())


course = CourseMenu("Основи Python", teacher)

while True:
    print("\n1 - Додати студента")
    print("2 - Показати студентів")
    print("3 - Знайти студента")
    print("0 - Вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        name = input("ПІБ: ")
        group = input("Група: ")
        course.add_student(Student(name, group))

    elif choice == "2":
        course.show_students()

    elif choice == "3":
        name = input("ПІБ для пошуку: ")
        student = course.find_student(name)

        if student:
            print(student.info())
        else:
            print("Учня не знайдено.")

    elif choice == "0":
        break

    else:
        print("Невідомий пункт меню.")
