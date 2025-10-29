class Course:
    def __init__(self, course_id, name, instructor, max_students=30, start_time="09:00", end_time="10:30", days="MWF"):
        self.course_id = course_id
        self.name = name
        self.instructor = instructor
        self.enrolled_students = set()
        self.max_students = max_students
        self.start_time = start_time
        self.end_time = end_time
        self.days = days
    
    def is_full(self):
        return len(self.enrolled_students) >= self.max_students
    
    def get_available_spots(self):
        return self.max_students - len(self.enrolled_students)
    
    def has_time_conflict(self, other_course):
        """Check if this course has a time conflict with another course"""
        # Check if days overlap
        self_days = set(self.days)
        other_days = set(other_course.days)
        if not self_days.intersection(other_days):
            return False  # No common days, no conflict
        
        # Convert time strings to minutes for comparison
        def time_to_minutes(time_str):
            hours, minutes = map(int, time_str.split(':'))
            return hours * 60 + minutes
        
        self_start = time_to_minutes(self.start_time)
        self_end = time_to_minutes(self.end_time)
        other_start = time_to_minutes(other_course.start_time)
        other_end = time_to_minutes(other_course.end_time)
        
        # Check for time overlap
        return not (self_end <= other_start or other_end <= self_start)
    
    def __str__(self):
        return f"Course(ID: {self.course_id}, Name: {self.name}, Instructor: {self.instructor}, Time: {self.days} {self.start_time}-{self.end_time}, Enrolled: {len(self.enrolled_students)}/{self.max_students})"
    
    def __repr__(self):
        return self.__str__()
