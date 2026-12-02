from flask import Flask, render_template_string, request, redirect, url_for
from grades import calculate_average, get_highest_grade, is_valid_grade, get_status
from itertools import count

app = Flask(__name__)
students = []
student_ids = count(1)

TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Student Records</title>
</head>
<body>
    <h1>Student Records</h1>
    {% if error %}<p>{{ error }}</p>{% endif %}
    <form method="post" action="{{ url_for('add_student') }}">
        <label for="name">Name:</label>
        <input type="text" id="name" name="name" required><br><br>
        <label for="grade">Grade:</label>
        <input type="number" id="grade" name="grade" min="0" max="100" step="1" required><br><br>
        <input type="submit" value="Add Student">
    </form>
    <table border="1">
        <tr>
            <th>ID</th><th>Name</th><th>Grade</th><th>Status</th><th>Delete</th>
        </tr>
        {% for student in students %}
        <tr>
            <td>{{ student.id }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.grade }}</td>
            <td>{{ get_status(student.grade) }}</td>
            <td>
                <form method="post" action="{{ url_for('delete_student', id=student.id) }}">
                    <input type="submit" value="Delete">
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
    <h2>Statistics</h2>
    <p>Registered Students: {{ students | length }}</p>
    <p>Average Grade: {{ '%.2f' | format(average_grade) }}</p>
    <p>Highest Grade: {{ highest_grade }}</p>
    <p>Passed Students: {{ passed_students }}</p>
    <p>Failed Students: {{ failed_students }}</p>
</body>
</html>
'''


def render_records(error=None):
    grades = [student['grade'] for student in students]
    return render_template_string(
        TEMPLATE,
        students=students,
        average_grade=calculate_average(grades),
        highest_grade=get_highest_grade(grades),
        passed_students=sum(1 for grade in grades if get_status(grade) == 'Passed'),
        failed_students=sum(1 for grade in grades if get_status(grade) == 'Failed'),
        get_status=get_status,
        error=error
    )


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        return add_student()
    return render_records()


@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form.get('name', '').strip()
    try:
        grade = int(request.form.get('grade', ''))
    except ValueError:
        return render_records('Error: Grade must be an integer.'), 400

    if not name or not is_valid_grade(grade):
        return render_records('Error: Enter a name and a grade from 0 to 100.'), 400

    students.append({'id': next(student_ids), 'name': name, 'grade': grade})
    return redirect(url_for('index'))


@app.route('/average_grade')
def average_grade():
    if not students:
        return 'No students registered.'
    grades = [student['grade'] for student in students]
    return f'Average Grade: {calculate_average(grades):.2f}'


@app.route('/highest_grade')
def highest_grade():
    if not students:
        return 'No students registered.'
    grades = [student['grade'] for student in students]
    return f'Highest Grade: {get_highest_grade(grades)}'


@app.route('/delete/<int:id>', methods=['POST'])
def delete_student(id):
    students[:] = [student for student in students if student['id'] != id]
    return redirect(url_for('index'))


@app.route('/count_students')
def count_students():
    return f'Number of Students: {len(students)}'


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
