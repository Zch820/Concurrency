from flask import Flask, render_template_string
import time
import random

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html dir="rtl" lang="fa">
<head>
    <meta charset="UTF-8">
    <title>{{ title }}</title>
    <style>
        body {
            font-family: Tahoma, sans-serif;
            background: #f0f0f0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
        }
        
        .course-card {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            width: 400px;
            text-align: center;
        }
        
        .title {
            color: #333;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 20px;
        }
        
        .master, .rate, .students, .level {
            padding: 10px;
            margin: 10px 0;
            background: #f9f9f9;
            border-radius: 8px;
        }
        
        .master { color: #e67e22; }
        .rate { color: #f39c12; }
        .students { color: #27ae60; }
        .level { color: #8e44ad; }
    </style>
</head>
<body>
    <div class="course-card">
        <h1 class="title">{{ title }}</h1>
        <div class="master">👨‍🏫 {{ master }}</div>
        <div class="rate">⭐ {{ rate }}</div>
        <div class="students">👨‍🎓 {{ students }}</div>
        <div class="level">📊 {{ level }}</div>
    </div>
</body>
</html>
'''

@app.route('/course/<int:course_id>')
def get_course(course_id):
    time.sleep(0.1)  # شبیه‌سازی تاخیر
    return render_template_string(
        HTML_TEMPLATE,
        title=f"دوره شماره {course_id}",
        master=f"استاد {course_id}",
        rate=f"{random.uniform(3, 5):.1f}",
        students=f"{random.randint(100, 10000)}",
        level=["مقدماتی", "متوسط", "پیشرفته"][course_id % 3]
    )

if __name__ == '__main__':
    app.run(host='localhost', port=5000, debug=True)
