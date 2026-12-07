from flask import Flask, request, render_template_string, redirect, jsonify

import grades

app = Flask(__name__)

# Store student records in a list of dictionaries
students = []
student_id_counter = 0

# HTML template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Student Grades</title>
</head>
<body>
    <h1>Student Grade Management</h1>
    
    {% if error_message %}
    <div style="color: red;">{{ error_message }}</div><br><br>
    {% endif %}
    
    <form method="POST">
        <label for="name">Student Name:</label><br>
        <input type="text" id="name" name="name"><br><br>
        
        <label for="grade">Grade:</label><br>
        <input type="number" id="grade" name="grade"><br><br>
        
        <button type="submit">Add Student</button>
    </form>
    
    <h2>All Student Records</h2>
    <table border="1">
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Grade</th>
            <th>Action</th>
        </tr>
        {% for student in students %}
        <tr>
            <td>{{ student['id'] }}</td>
            <td>{{ student['name'] }}</td>
            <td>{{ student['grade'] }}</td>
            <td><form method="POST" action="/delete/{{ student['id'] }}"><button type="submit" style="color: red;">Delete</button></form></td>
        </tr>
        {% endfor %}
    </table>
    
    <h2>Statistics</h2>
    {% if students %}
    <p>Total students: {{ total_students }}</p>
    <p>Average grade: {{ average_grade }}</p>
    <p>Highest grade student: {{ highest_student_name }} (Grade: {{ highest_student_grade }})</p>
    <p>Passed students: {{ passed_students_count }}</p>
    <p>Failed students: {{ failed_students_count }}</p>
    {% else %}
    <p>No students registered yet.</p>
    {% endif %}
</body>
</html>
'''

def count_students(students_list):
    """Count the number of registered students."""
    return len(students_list)

def calculate_average_grade(students_list):
    """Calculate the average grade of all students."""
    return round(grades.calculate_average([s['grade'] for s in students_list]), 2)

def find_highest_grade_student(students_list):
    """Find the student with the highest grade."""
    if not students_list:
        return None, None
    highest = grades.get_highest_grade([s['grade'] for s in students_list])
    highest_student = next(s for s in students_list if s['grade'] == highest)
    return highest_student['name'], highest_student['grade']

def get_status(grade):
    """Determine the status of a grade."""
    return grades.get_status(grade)

@app.route('/', methods=['GET', 'POST'])
def index():
    error_message = None
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        grade_str = request.form.get('grade', '')
        
        # Validate inputs
        if not name:
            error_message = "Student name cannot be empty."
        else:
            try:
                grade = int(grade_str)
                
                if not grades.is_valid_grade(grade):
                    error_message = "Grade must be between 0 and 100."
                else:
                    global student_id_counter
                    student_id_counter += 1
                    students.append({'id': student_id_counter, 'name': name, 'grade': grade})
                    return redirect('/')
            except ValueError:
                error_message = "Grade must be an integer."
    
    # Calculate statistics
    total_students = count_students(students)
    average_grade = calculate_average_grade(students)
    highest_student_name, highest_student_grade = find_highest_grade_student(students)
    passed_students_count = sum(1 for student in students if grades.get_status(student['grade']) == "Passed")
    failed_students_count = sum(1 for student in students if grades.get_status(student['grade']) == "Failed")
    
    return render_template_string(HTML_TEMPLATE, students=students, 
                                   total_students=total_students,
                                   average_grade=average_grade,
                                   highest_student_name=highest_student_name,
                                   highest_student_grade=highest_student_grade,
                                   passed_students_count=passed_students_count,
                                   failed_students_count=failed_students_count,
                                   error_message=error_message)

@app.route('/delete/<int:student_id>', methods=['POST'])
def delete_student(student_id):
    """Delete a student by their ID."""
    global students
    
    # Find and remove the student with matching ID
    students = [s for s in students if s['id'] != student_id]
    
    # Redirect back to main page
    return redirect('/')

@app.route('/api/students', methods=['GET'])
def get_students():
    """Return all registered students in JSON format."""
    return jsonify(students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
