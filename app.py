from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

students = []

<<<<<<< HEAD
@app.route('/')
def index():
=======
def calculate_average(grades):
    if not grades:
        return 0
    return sum(grades) / len(grades)

def get_highest_grade(grades):
    if not grades:
        return 0
    return max(grades)

def is_valid_grade(grade):
    return isinstance(grade, int) and 0 <= grade <= 100

def get_status(grade):
    if is_valid_grade(grade):
        return 'Passed' if grade >= 60 else 'Failed'
    return 'Invalid Grade'

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        grade = request.form['grade']
        try:
            grade = int(grade)
            if not is_valid_grade(grade):
                return "Grade must be between 0 and 100."
            student_id = len(students)
            students.append({'id': student_id, 'name': name, 'grade': grade})
            return render_template_string('''
                <html>
                <head>
                    <title>Student Records</title>
                </head>
                <body>
                    <h1>Student Records</h1>
                    <table border="1">
                        <tr>
                            <th>ID</th>
                            <th>Name</th>
                            <th>Grade</th>
                            <th>Delete</th>
                        </tr>
                        {% for student in students %}
                        <tr>
                            <td>{{ student.id }}</td>
                            <td>{{ student.name }}</td>
                            <td>{{ student.grade }}</td>
                            <td><form method="post" action="/delete/{{ student.id }}">
                                <input type="hidden" name="id" value="{{ student.id }}">
                                <input type="submit" value="Delete">
                            </form></td>
                        </tr>
                        {% endfor %}
                    </table>
                    <h2>Statistics</h2>
                    <p>Registered Students: {{ len(students) }}</p>
                    <p>Average Grade: {{ average_grade }}</p>
                    <p>Highest Grade: {{ highest_grade }}</p>
                    <p>Passed Students: {{ passed_students }}</p>
                    <p>Failed Students: {{ failed_students }}</p>
                </body>
                </html>
            ''', students=students, average_grade=calculate_average([student['grade'] for student in students]), highest_grade=get_highest_grade([student['grade'] for student in students]), passed_students=sum(1 for student in students if get_status(student['grade']) == 'Passed'), failed_students=sum(1 for student in students if get_status(student['grade']) == 'Failed'))
        except ValueError:
            return "Invalid grade. Please enter a number."
>>>>>>> 49381c2 (feat: add functions for grade validation, average, highest grade calculation, and student pass/fail status calculation)
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Add Student">
            </form>
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student['id'] }}</td>
                    <td>{{ student['name'] }}</td>
                    <td>{{ student['grade'] }}</td>
                    <td><a href="/delete/{{ student['id'] }}">Delete</a></td>
                </tr>
                {% endfor %}
            </table>
        </body>
        </html>
    ''')

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = request.form['grade']
    try:
        grade = int(grade)
        if not name or grade < 0 or grade > 100:
            raise ValueError("Invalid input.")
        students.append({'id': len(students) + 1, 'name': name, 'grade': grade})
        return redirect('/')
    except ValueError as e:
        return f"Error: {e}"

@app.route('/average_grade')
def average_grade():
    if not students:
        return "No students registered."
    total_grade = sum(student['grade'] for student in students)
    average_grade = total_grade / len(students)
    return f"Average Grade: {average_grade:.2f}"

@app.route('/highest_grade')
def highest_grade():
    if not students:
        return "No students registered."
    highest_grade = max(student['grade'] for student in students)
    return f"Highest Grade: {highest_grade}"

@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect('/')

@app.route('/count_students')
def count_students():
    return f"Number of Students: {len(students)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
