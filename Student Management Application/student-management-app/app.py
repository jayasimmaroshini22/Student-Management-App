from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
students = []

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Student Management</title><style>
body{font-family:Arial,sans-serif;background:#f2f5fa;margin:0;padding:30px;color:#17233b}
main{max-width:750px;margin:auto;background:white;padding:30px;border-radius:14px;box-shadow:0 4px 18px #ccd3df}
h1{color:#2354a4}input{padding:11px;margin:5px;border:1px solid #aab6c8;border-radius:6px}button{background:#2354a4;color:white;border:0;padding:11px 15px;border-radius:6px;cursor:pointer}
li{padding:12px;border-bottom:1px solid #ddd;display:flex;justify-content:space-between;gap:10px;align-items:center}
.delete{background:#b42318}form.inline{display:inline}</style></head>
<body><main><h1>Student Management Application</h1><p>Add students and manage their courses.</p>
<form action="/add" method="post"><input name="name" placeholder="Student name" maxlength="100" required><input name="course" placeholder="Course" maxlength="100" required><button>Add Student</button></form>
<h2>Student List</h2><ul>{% for student in students %}<li><span>{{ student.name }} - {{ student.course }}</span><form class="inline" action="/delete/{{ loop.index0 }}" method="post"><button class="delete">Delete</button></form></li>{% else %}<li>No students yet.</li>{% endfor %}</ul>
</main></body></html>"""

@app.get('/')
def home():
    return render_template_string(PAGE, students=students)

@app.post('/add')
def add():
    name = request.form.get('name', '').strip()
    course = request.form.get('course', '').strip()
    if name and course and len(name) <= 100 and len(course) <= 100:
        students.append({'name': name, 'course': course})
    return redirect('/')

@app.post('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(students):
        students.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
