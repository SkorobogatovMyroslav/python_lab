class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"


s1 = Student("Anna Ivanenko", "IT-10")
s2 = Student("Ivan Petrenko", "IT-10")
print(s1.info())
print(s2.info())


===============================================================================================================================


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


people = [
    Person("Ivan Komarov"),
    Student("Anna Ivanenko", "IT-10"),
    Student("Oleh Bondar", "IT-11"),
    Teacher("Olena Kovalenko", "Python"),
]

for person in people:
    print(person.info())


============================================================================================================================================


class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        for existing in self.students:
            if existing.name.lower() == student.name.lower():
                print(f"Студент {student.name} вже є на курсі.")
                return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True
        return False

    def show_students(self):
        print(f"Курс: {self.title}")
        print(self.teacher.info())
        print("Студенти:")
        if not self.students:
            print("Список порожній.")
        else:
            for index, student in enumerate(self.students, start=1):
                print(f"{index}. {student.info()}")


teacher_py = Teacher("Olena Kovalenko", "Python")
course_demo = Course("Python", teacher_py)

course_demo.add_student(Student("Anna Ivanenko", "IT-10"))
course_demo.add_student(Student("Ivan Petrenko", "IT-10"))
course_demo.add_student(Student("Olha Melnyk", "IT-11"))
course_demo.add_student(Student("Max Koval", "IT-11"))

course_demo.remove_student("Ivan Petrenko")
course_demo.show_students()


===================================================================================================================================================

class StudentFull(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
            return True
        return False

    def average(self):
        if len(self.grades) == 0:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def info(self):
        grades_str = ", ".join(str(g) for g in self.grades) if self.grades else "немає"
        return (
            f"Учень: {self.name}, група: {self.group}, "
            f"оцінки: [{grades_str}], середній бал: {self.average():.2f}"
        )


class CourseFull:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        if self.find_student(student.name) is not None:
            return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        student = self.find_student(name)
        if student:
            self.students.remove(student)
            return True
        return False

    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None

    def add_grade_to_student(self, name, grade):
        student = self.find_student(name)
        if student is None:
            return "not_found"
        if student.add_grade(grade):
            return "ok"
        return "invalid_grade"

    def show_students(self):
        print(f"\nКурс: {self.title}")
        print(self.teacher.info())
        print("Студенти:")
        if not self.students:
            print("Список студентів порожній.")
        else:
            for index, student in enumerate(self.students, start=1):
                print(f"{index}. {student.info()}")

    def show_rating(self):
        print("\nРейтинг:")
        if not self.students:
            print("Немає студентів для формування рейтингу.")
            return
        sorted_students = sorted(
            self.students, key=lambda s: s.average(), reverse=True
        )
        for index, student in enumerate(sorted_students, start=1):
            print(f"{index}. {student.name} — {student.average():.2f}")


def save_data(course, filename="course_data.txt"):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in course.students:
                grades_text = ",".join(str(g) for g in student.grades)
                print(f"{student.name};{student.group};{grades_text}", file=file)
        print("Дані збережено.")
    except OSError as error:
        print(f"Помилка при збереженні файла: {error}")


def load_data(course, filename="course_data.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                clean_line = line.strip()
                if not clean_line:
                    continue
                parts = clean_line.split(";")
                if len(parts) != 3:
                    print(f"Попередження: некоректний формат у рядку {line_num}.")
                    continue

                name, group, grades_text = parts
                student = StudentFull(name.strip(), group.strip())

                if grades_text.strip():
                    for g_str in grades_text.split(","):
                        try:
                            grade = int(g_str.strip())
                            if not student.add_grade(grade):
                                print(
                                    f"Попередження: оцінка {grade} поза межами 1–12 у рядку {line_num}."
                                )
                        except ValueError:
                            print(
                                f"Попередження: некоректна оцінка '{g_str}' у рядку {line_num}."
                            )

                course.add_student(student)
        print("Дані з файла завантажено.")
    except FileNotFoundError:
        print("Файл course_data.txt не знайдено. Роботу розпочато з порожнім списком.")
    except OSError as error:
        print(f"Помилка читання файла: {error}")


def main():
    teacher = Teacher("Olena Kovalenko", "Python")
    course = CourseFull("Основи Python", teacher)
    load_data(course)

    while True:
        print("\n--- МЕНЮ ---")
        print("1 — показати курс")
        print("2 — додати студента")
        print("3 — видалити студента")
        print("4 — знайти студента")
        print("5 — виставити оцінку")
        print("6 — показати рейтинг")
        print("7 — зберегти дані")
        print("0 — вихід")

        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            course.show_students()

        elif choice == "2":
            name = input("ПІБ студента: ").strip()
            group = input("Група: ").strip()
            if not name or not group:
                print("Помилка: ПІБ та група не можуть бути порожніми.")
                continue
            if course.add_student(StudentFull(name, group)):
                print("Студента додано.")
            else:
                print("Помилка: студент із таким ПІБ вже існує.")

        elif choice == "3":
            name = input("ПІБ студента для видалення: ").strip()
            if course.remove_student(name):
                print("Студента видалено.")
            else:
                print("Учня не знайдено.")

        elif choice == "4":
            name = input("ПІБ для пошуку: ").strip()
            student = course.find_student(name)
            if student:
                print(student.info())
            else:
                print("Учня не знайдено.")

        elif choice == "5":
            name = input("ПІБ студента: ").strip()
            grade_input = input("Оцінка (1–12): ").strip()
            try:
                grade = int(grade_input)
            except ValueError:
                print("Помилка: оцінка має бути цілим числом.")
                continue

            status = course.add_grade_to_student(name, grade)
            if status == "ok":
                print("Оцінку додано.")
            elif status == "not_found":
                print("Учня не знайдено.")
            elif status == "invalid_grade":
                print("Помилка: оцінка має бути в діапазоні від 1 до 12.")

        elif choice == "6":
            course.show_rating()

        elif choice == "7":
            save_data(course)

        elif choice == "0":
            print("Завершення роботи.")
            break

        else:
            print("Невідомий пункт меню. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
