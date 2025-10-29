class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.registered_courses = set()
    
    def __str__(self):
        return f"Student(ID: {self.student_id}, Name: {self.name}, Courses: {len(self.registered_courses)})"
    
    def __repr__(self):
        return self.__str__()
