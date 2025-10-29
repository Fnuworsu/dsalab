import csv
import os
from student_class import Student
from course_class import Course

class EnrollmentSystem:
    def __init__(self):
        self.students = {}  # Dictionary: student_id -> Student object
        self.courses = {}   # Dictionary: course_id -> Course object
        self.load_data()
    
    def load_data(self):
        """Load student and course data from CSV files"""
        try:
            # Load students
            if os.path.exists('students.csv'):
                with open('students.csv', 'r', newline='', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        student = Student(row['student_id'], row['name'])
                        if 'registered_courses' in row and row['registered_courses']:
                            courses = row['registered_courses'].split(';')
                            student.registered_courses = set(courses)
                        self.students[row['student_id']] = student
            
            # Load courses
            if os.path.exists('courses.csv'):
                with open('courses.csv', 'r', newline='', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        course = Course(
                            row['course_id'], 
                            row['name'], 
                            row['instructor'], 
                            int(row.get('max_students', 30)),
                            row.get('start_time', '09:00'),
                            row.get('end_time', '10:30'),
                            row.get('days', 'MWF')
                        )
                        if 'enrolled_students' in row and row['enrolled_students']:
                            students = row['enrolled_students'].split(';')
                            course.enrolled_students = set(students)
                        self.courses[row['course_id']] = course
            
            # Create default courses if none exist
            if not self.courses:
                self.create_default_courses()
            
            # Load enrollments
            if os.path.exists('enrollments.csv'):
                with open('enrollments.csv', 'r', newline='', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        self.enroll_student_direct(row['student_id'], row['course_id'])
                        
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def create_default_courses(self):
        """Create 100 courses with proper time scheduling"""
        import random
        
        # Time slots (start_time, end_time)
        time_slots = [
            ("08:00", "09:15"), ("09:30", "10:45"), ("11:00", "12:15"), 
            ("13:00", "14:15"), ("14:30", "15:45"), ("16:00", "17:15"),
            ("17:30", "18:45"), ("19:00", "20:15")
        ]
        
        # Day combinations
        day_combinations = ["MWF", "TTH", "MW", "WF", "TH", "F", "S"]
        
        # Course subjects and prefixes
        subjects = [
            ("CS", "Computer Science"), ("MATH", "Mathematics"), ("PHYS", "Physics"),
            ("CHEM", "Chemistry"), ("BIOL", "Biology"), ("ENG", "English"),
            ("HIST", "History"), ("PSYC", "Psychology"), ("ECON", "Economics"),
            ("PHIL", "Philosophy"), ("ART", "Art"), ("MUS", "Music"),
            ("PE", "Physical Education"), ("SPAN", "Spanish"), ("FREN", "French"),
            ("GEOL", "Geology"), ("POLI", "Political Science"), ("SOC", "Sociology"),
            ("ANTH", "Anthropology"), ("STAT", "Statistics")
        ]
        
        # Instructor names
        instructors = [
            "Dr. Smith", "Dr. Johnson", "Dr. Williams", "Dr. Brown", "Dr. Jones",
            "Prof. Davis", "Prof. Miller", "Prof. Wilson", "Prof. Moore", "Prof. Taylor",
            "Dr. Anderson", "Dr. Thomas", "Dr. Jackson", "Dr. White", "Dr. Harris",
            "Prof. Martin", "Prof. Thompson", "Prof. Garcia", "Prof. Martinez", "Prof. Robinson"
        ]
        
        # Course topics by subject
        course_topics = {
            "CS": ["Programming I", "Programming II", "Data Structures", "Algorithms", "Database Systems"],
            "MATH": ["Calculus I", "Calculus II", "Linear Algebra", "Statistics", "Discrete Math"],
            "PHYS": ["Physics I", "Physics II", "Mechanics", "Thermodynamics", "Quantum Physics"],
            "CHEM": ["General Chemistry I", "General Chemistry II", "Organic Chemistry", "Physical Chemistry", "Biochemistry"],
            "BIOL": ["Biology I", "Biology II", "Genetics", "Ecology", "Microbiology"],
            "ENG": ["Composition I", "Composition II", "Literature", "Creative Writing", "Technical Writing"],
            "HIST": ["World History", "American History", "European History", "Ancient Civilizations", "Modern History"],
            "PSYC": ["General Psychology", "Developmental Psychology", "Social Psychology", "Cognitive Psychology", "Abnormal Psychology"],
            "ECON": ["Microeconomics", "Macroeconomics", "International Economics", "Economic Theory", "Business Economics"],
            "PHIL": ["Introduction to Philosophy", "Ethics", "Logic", "Metaphysics", "Philosophy of Mind"]
        }
        
        courses_created = 0
        course_number = 101
        
        for subject_code, subject_name in subjects:
            topics = course_topics.get(subject_code, ["Introduction", "Intermediate", "Advanced", "Special Topics", "Seminar"])
            
            for i in range(5):  # 5 courses per subject = 100 total
                if courses_created >= 100:
                    break
                    
                course_id = f"{subject_code}{course_number + i}"
                course_name = f"{topics[i % len(topics)]}"
                if subject_code not in ["CS", "MATH", "PHYS", "CHEM", "BIOL"]:
                    course_name = f"{subject_name}: {course_name}"
                
                instructor = random.choice(instructors)
                max_students = random.choice([20, 25, 30, 35, 40])
                start_time, end_time = random.choice(time_slots)
                days = random.choice(day_combinations)
                
                course = Course(course_id, course_name, instructor, max_students, start_time, end_time, days)
                self.courses[course_id] = course
                courses_created += 1
            
            course_number += 100  # Next subject starts at x201, x301, etc.
            
        self.save_data()
        print(f"Created {courses_created} courses with time scheduling")
    
    def save_data(self):
        """Save all data to CSV files"""
        try:
            # Save students
            with open('students.csv', 'w', newline='', encoding='utf-8') as file:
                fieldnames = ['student_id', 'name', 'registered_courses']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                for student in self.students.values():
                    writer.writerow({
                        'student_id': student.student_id,
                        'name': student.name,
                        'registered_courses': ';'.join(student.registered_courses)
                    })
            
            # Save courses
            with open('courses.csv', 'w', newline='', encoding='utf-8') as file:
                fieldnames = ['course_id', 'name', 'instructor', 'max_students', 'start_time', 'end_time', 'days', 'enrolled_students']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                for course in self.courses.values():
                    writer.writerow({
                        'course_id': course.course_id,
                        'name': course.name,
                        'instructor': course.instructor,
                        'max_students': course.max_students,
                        'start_time': course.start_time,
                        'end_time': course.end_time,
                        'days': course.days,
                        'enrolled_students': ';'.join(course.enrolled_students)
                    })
            
            # Save enrollments
            with open('enrollments.csv', 'w', newline='', encoding='utf-8') as file:
                fieldnames = ['student_id', 'course_id']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                for student_id, student in self.students.items():
                    for course_id in student.registered_courses:
                        writer.writerow({
                            'student_id': student_id,
                            'course_id': course_id
                        })
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def register_student(self, student_id, name):
        """Register a new student with enhanced validation"""
        # Enhanced input validation
        if not student_id or not student_id.strip():
            return False, "Student ID cannot be empty"
        if not name or not name.strip():
            return False, "Student name cannot be empty"
        if len(student_id) < 3:
            return False, "Student ID must be at least 3 characters long"
        if len(name) < 2:
            return False, "Student name must be at least 2 characters long"
        if not student_id.replace('_', '').replace('-', '').isalnum():
            return False, "Student ID can only contain letters, numbers, hyphens, and underscores"
        
        if student_id in self.students:
            return False, f"Student ID '{student_id}' already exists. Please choose a different ID."
        
        # Check for duplicate names (warning, but allow)
        existing_names = [student.name.lower() for student in self.students.values()]
        if name.lower() in existing_names:
            # Allow but provide warning in the success message
            student = Student(student_id, name)
            self.students[student_id] = student
            self.save_data()
            return True, f"Student registered successfully. Note: Another student with the name '{name}' already exists."
        
        student = Student(student_id, name)
        self.students[student_id] = student
        self.save_data()
        return True, f"Student '{name}' registered successfully with ID '{student_id}'"
    
    def add_course(self, course_id, name, instructor, max_students=30):
        """Add a new course"""
        if course_id in self.courses:
            return False, "Course ID already exists"
        
        course = Course(course_id, name, instructor, max_students)
        self.courses[course_id] = course
        self.save_data()
        return True, "Course added successfully"
    
    def view_available_courses(self):
        """View all available courses"""
        available_courses = []
        for course in self.courses.values():
            available_courses.append({
                'course_id': course.course_id,
                'name': course.name,
                'instructor': course.instructor,
                'enrolled': len(course.enrolled_students),
                'max_students': course.max_students,
                'available_spots': course.get_available_spots(),
                'is_full': course.is_full(),
                'start_time': course.start_time,
                'end_time': course.end_time,
                'days': course.days,
                'schedule': f"{course.days} {course.start_time}-{course.end_time}"
            })
        return available_courses
    
    def enroll_student_direct(self, student_id, course_id):
        """Direct enrollment without validation (for loading data)"""
        if student_id in self.students and course_id in self.courses:
            self.students[student_id].registered_courses.add(course_id)
            self.courses[course_id].enrolled_students.add(student_id)
    
    def enroll_student(self, student_id, course_id):
        """Enroll a student in a course with enhanced validation and schedule conflict prevention"""
        # Basic validation
        if not student_id or not student_id.strip():
            return False, "Student ID cannot be empty"
        if not course_id or not course_id.strip():
            return False, "Course ID cannot be empty"
            
        if student_id not in self.students:
            return False, f"Student '{student_id}' not found. Please register the student first."
        
        if course_id not in self.courses:
            return False, f"Course '{course_id}' not found. Please add the course first."
        
        student = self.students[student_id]
        course = self.courses[course_id]
        
        # Check if already enrolled
        if course_id in student.registered_courses:
            return False, f"Student {student_id} is already enrolled in {course.name}"
        
        # Check course capacity
        if course.is_full():
            return False, f"Course '{course.name}' is full (maximum {course.max_students} students). Current enrollment: {len(course.enrolled_students)}"
        
        # Check for schedule conflicts with student's existing courses
        for existing_course_id in student.registered_courses:
            if existing_course_id in self.courses:
                existing_course = self.courses[existing_course_id]
                if course.has_time_conflict(existing_course):
                    return False, f"Schedule conflict: {course.name} ({course.days} {course.start_time}-{course.end_time}) conflicts with {existing_course.name} ({existing_course.days} {existing_course.start_time}-{existing_course.end_time})"
        
        # All validations passed - enroll the student
        student.registered_courses.add(course_id)
        course.enrolled_students.add(student_id)
        self.save_data()
        return True, f"Student {student.name} successfully enrolled in {course.name}"
    
    def drop_course(self, student_id, course_id):
        """Drop a student from a course with enhanced validation and feedback"""
        # Enhanced input validation
        if not student_id or not student_id.strip():
            return False, "Student ID cannot be empty"
        if not course_id or not course_id.strip():
            return False, "Course ID cannot be empty"
            
        if student_id not in self.students:
            return False, f"Student '{student_id}' not found"
        
        if course_id not in self.courses:
            return False, f"Course '{course_id}' not found"
        
        student = self.students[student_id]
        course = self.courses[course_id]
        
        if course_id not in student.registered_courses:
            return False, f"Student {student.name} is not enrolled in {course.name}"
        
        # Check if this is the student's last course (optional warning)
        if len(student.registered_courses) == 1:
            # Still allow dropping, but provide informative message
            student.registered_courses.remove(course_id)
            course.enrolled_students.remove(student_id)
            self.save_data()
            return True, f"Student {student.name} dropped {course.name}. Note: Student is no longer enrolled in any courses."
        
        student.registered_courses.remove(course_id)
        course.enrolled_students.remove(student_id)
        self.save_data()
        return True, f"Student {student.name} successfully dropped {course.name}. Remaining courses: {len(student.registered_courses)}"
    
    def get_student_courses(self, student_id):
        """Get all courses for a student"""
        if student_id not in self.students:
            return []
        
        student = self.students[student_id]
        courses = []
        for course_id in student.registered_courses:
            if course_id in self.courses:
                course = self.courses[course_id]
                courses.append({
                    'course_id': course.course_id,
                    'name': course.name,
                    'instructor': course.instructor,
                    'schedule': f"{course.days} {course.start_time}-{course.end_time}",
                    'days': course.days,
                    'start_time': course.start_time,
                    'end_time': course.end_time
                })
        return courses
    
    def get_all_students(self):
        """Get all registered students"""
        return [
            {
                'student_id': student.student_id,
                'name': student.name,
                'course_count': len(student.registered_courses)
            }
            for student in self.students.values()
        ]
    
    def get_enrollment_statistics(self):
        """Get comprehensive enrollment statistics"""
        total_students = len(self.students)
        total_courses = len(self.courses)
        total_enrollments = sum(len(student.registered_courses) for student in self.students.values())
        
        # Course capacity analysis
        full_courses = sum(1 for course in self.courses.values() if course.is_full())
        total_capacity = sum(course.max_students for course in self.courses.values())
        capacity_utilization = (total_enrollments / total_capacity * 100) if total_capacity > 0 else 0
        
        # Student enrollment distribution
        students_with_no_courses = sum(1 for student in self.students.values() if len(student.registered_courses) == 0)
        
        return {
            'total_students': total_students,
            'total_courses': total_courses,
            'total_enrollments': total_enrollments,
            'full_courses': full_courses,
            'capacity_utilization': round(capacity_utilization, 1),
            'students_with_no_courses': students_with_no_courses,
            'average_courses_per_student': round(total_enrollments / total_students, 1) if total_students > 0 else 0
        }
    
    def validate_system_integrity(self):
        """Validate data integrity across the system"""
        errors = []
        
        # Check for orphaned enrollments
        for student_id, student in self.students.items():
            for course_id in student.registered_courses:
                if course_id not in self.courses:
                    errors.append(f"Student {student_id} enrolled in non-existent course {course_id}")
                elif student_id not in self.courses[course_id].enrolled_students:
                    errors.append(f"Enrollment mismatch: Student {student_id} thinks they're in {course_id}, but course doesn't have them")
        
        # Check for orphaned course enrollments
        for course_id, course in self.courses.items():
            for student_id in course.enrolled_students:
                if student_id not in self.students:
                    errors.append(f"Course {course_id} has non-existent student {student_id}")
                elif course_id not in self.students[student_id].registered_courses:
                    errors.append(f"Enrollment mismatch: Course {course_id} thinks {student_id} is enrolled, but student doesn't have this course")
        
        return errors
