class Mentor:
    def __init__(self, first_name, last_name, courses=None):
        self.first_name = first_name
        self.last_name = last_name
        self.courses_attached = courses if courses is not None else []

    def __str__(self):
        return f"{self.first_name}{self.last_name}, courses: {' ,'.join(self.courses)}"

class Lecturer(Mentor):    #класс Лекторы материнского класса Менторы
    def __init__(self, first_name, last_name, courses=None):
        super().__init__(first_name, last_name, courses)
        self.grades = {} # Оценки по курсам

    def add_grade(self, course, grade):
        """Добавляет оценку по курсу."""
        if course not in self.grades:
            self.grades[course] = []
        self.grades[course].append(grade)

    def average_grade(self):
        """Возвращает среднюю оценку по всем курсам."""
        total_grades = []
        for grades in self.grades.values():
            total_grades.extend(grades)
        return sum(total_grades) / len(total_grades) if total_grades else 0

    def __str__(self):
        return f"Lecturer: {super().__str__()}"

class Reviewer(Mentor):    #класс Рецензент материнского класса Менторы
    def __init__(self, first_name, last_name, courses=None):
        super().__init__(first_name, last_name, courses)

    def review_homework(self, homework):
        return f"Reviewer {self.first_name} {self.last_name} reviewed the homework: {homework}"

    def __str__(self):
        return f"Reviewer: {super().__str__()}"