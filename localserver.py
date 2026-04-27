# localserver.py (نسخه HTML)
from flask import Flask, render_template_string
import time
import random

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<body>
    <h1 class="my-16 text-4xl md:text-6xl md:my-20 font-bold">{{ title }}</h1>
    <a class="underline text-blue text-xl font-semibold">{{ master }}</a>
    <div class="flex items-center gap-10">
        <span class="text-2xl font-medium">{{ rate }}</span>
    </div>
    <div class="flex items-center gap-4">
        <span class="text-xl font-semibold">{{ students }}</span>
    </div>
    <span class="text-lg font-bold md:font-medium">{{ level }}</span>
</body>
</html>
'''

@app.route('/course/<int:course_id>')
def get_course(course_id):
    time.sleep(0.1)  # شبیه‌سازی تأخیر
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
