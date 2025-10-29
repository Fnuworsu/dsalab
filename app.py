from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from enrollment_system import EnrollmentSystem
import os

app = Flask(__name__)
app.secret_key = 'university_registration_secret_key'

# Initialize the enrollment system
enrollment_system = EnrollmentSystem()

@app.route('/')
def index():
    return render_template('index.html', student=None)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        student_id = request.form['student_id']
        name = request.form['name']
        
        if not student_id or not name:
            flash('Student ID and Name are required', 'error')
            return render_template('signup.html', student=None)
        
        success, message = enrollment_system.register_student(student_id, name)
        if success:
            flash(message, 'success')
            return redirect(url_for('student_dashboard', student_id=student_id))
        else:
            flash(message, 'error')
    
    return render_template('signup.html', student=None)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        student_id = request.form['student_id']
        
        if not student_id:
            flash('Student ID is required', 'error')
            return render_template('login.html', student=None)
        
        if student_id not in enrollment_system.students:
            flash('Student ID not found. Please sign up first.', 'error')
            return render_template('login.html', student=None)
        
        return redirect(url_for('student_dashboard', student_id=student_id))
    
    return render_template('login.html', student=None)

@app.route('/student/<student_id>/dashboard')
def student_dashboard(student_id):
    if student_id not in enrollment_system.students:
        flash('Student not found', 'error')
        return redirect(url_for('login'))
    
    student = enrollment_system.students[student_id]
    enrolled_courses = enrollment_system.get_student_courses(student_id)
    available_courses = [course for course in enrollment_system.view_available_courses() 
                        if course['course_id'] not in student.registered_courses]
    
    return render_template('student_dashboard.html', 
                         student=student, 
                         enrolled_courses=enrolled_courses,
                         available_courses=available_courses)

# Removed public student listings - keeping data private

@app.route('/courses')
@app.route('/courses/<student_id>')
def courses(student_id=None):
    available_courses = enrollment_system.view_available_courses()
    student = None
    if student_id and student_id in enrollment_system.students:
        student = enrollment_system.students[student_id]
    return render_template('courses.html', courses=available_courses, student=student)

# Removed course management - focusing on student functionality only

@app.route('/student/<student_id>/enroll/<course_id>', methods=['POST'])
def enroll_in_course(student_id, course_id):
    if student_id not in enrollment_system.students:
        flash('Student not found', 'error')
        return redirect(url_for('login'))
    
    success, message = enrollment_system.enroll_student(student_id, course_id)
    if success:
        flash(message, 'success')
    else:
        flash(message, 'error')
    
    return redirect(url_for('student_dashboard', student_id=student_id))

@app.route('/student/<student_id>/drop/<course_id>', methods=['POST'])
def drop_student_course(student_id, course_id):
    if student_id not in enrollment_system.students:
        flash('Student not found', 'error')
        return redirect(url_for('login'))
    
    success, message = enrollment_system.drop_course(student_id, course_id)
    if success:
        flash(message, 'success')
    else:
        flash(message, 'error')
    
    return redirect(url_for('student_dashboard', student_id=student_id))

# Removed admin functions - keeping it simple and private

@app.route('/student/<student_id>/courses')
def student_courses(student_id):
    courses = enrollment_system.get_student_courses(student_id)
    student = enrollment_system.students.get(student_id)
    if not student:
        flash('Student not found', 'error')
        return redirect(url_for('students'))
    
    return render_template('student_courses.html', 
                         student=student, 
                         courses=courses)

@app.route('/api/student/<student_id>/courses')
def api_student_courses(student_id):
    courses = enrollment_system.get_student_courses(student_id)
    return jsonify(courses)

# Removed admin functions - keeping it simple and private

if __name__ == '__main__':
    app.run(debug=True, port=5000)
