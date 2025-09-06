from mentors import Lecturer

class Student:
    def __init__(self, firsr_name, last_name, gender):
        self.firsr_name = firsr_name
        self.last_name = last_name
        self.gender = gender
#        self.finished_courses = []
        self.courses_in_progress = []
#        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        """Выставляет оценку лектору по курсу."""
        if not isinstance(lecturer, Lecturer):
            return "Ошибка: Это не лектор."
        if course not in self.courses_in_progress:
            return "Ошибка: Вы не проходите этот курс."
        if course not in lecturer.courses_attached:
            return "Ошибка: Лектор не прикреплен к курсу."


        lecturer.add_grade(course, grade)  # Добавляем оценку
        return None