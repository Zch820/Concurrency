urls = [
    "http://localhost:5000/course/1",
    "http://localhost:5000/course/2",
    "http://localhost:5000/course/3",
    "http://localhost:5000/course/4",
    "http://localhost:5000/course/5",
    "http://localhost:5000/course/6",
    "http://localhost:5000/course/7",
    "http://localhost:5000/course/8",
    "http://localhost:5000/course/9",
    "http://localhost:5000/course/10",
    "http://localhost:5000/course/11",
    "http://localhost:5000/course/12",
    "http://localhost:5000/course/13",
    "http://localhost:5000/course/14",
    "http://localhost:5000/course/15",
    "http://localhost:5000/course/16",
    "http://localhost:5000/course/17",
    "http://localhost:5000/course/18",
    "http://localhost:5000/course/19",
    "http://localhost:5000/course/20",
]


from abc import ABC


class BaseScraper(ABC):
    def __init__(self):
        self.data = {
            "url": None,
            "title": None,
            "master name": None,
            "rate": None,
            "student-count": None,
            "level": None,
        }
        self.soup = None
    
    def _tags(self, html_tag, class_tag):
        return self.soup.find(html_tag, class_=class_tag)
    
    def scrape_title(self):
        title_tag = self._tags('h1', None)
        self.data['title'] = title_tag.text.strip() if title_tag else "عنوان یافت نشد"
    
    def scrape_teacher(self):
        teacher_tag = self._tags('div', 'master')
        self.data['master name'] = teacher_tag.text.strip() if teacher_tag else "نام استاد یافت نشد"
    
    def scrape_rate(self):
        rating_tag = self._tags('div', 'rate')
        self.data['rate'] = rating_tag.text.strip() if rating_tag else "امتیاز یافت نشد"
    
    def scrape_student_count(self):
        students_tag = self._tags('div', 'students')
        self.data['student-count'] = students_tag.text.strip() if students_tag else "تعداد دانشجویان یافت نشد"
    
    def scrape_level(self):
        level_tag = self._tags('div', 'level')
        self.data['level'] = level_tag.text.strip() if level_tag else "سطح دوره یافت نشد"
