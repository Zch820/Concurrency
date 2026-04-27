import requests
from bs4 import BeautifulSoup
import json
from logger import Logger
from common import urls as URL

class ScrapeCourseData():
    def __init__(self):
        self.data = {
            "url": None,
            "title": None,
            "master name": None,
            "rate": None,
            "student-count": None,
            "level": None,
        }

    def set_headers(self, url):
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # HTTP Errors
        self.soup = BeautifulSoup(response.text, 'html.parser')
        self.data['url'] = url

    def _tags(self, html_tag, class_tag):
        return self.soup.find(html_tag, class_=class_tag)
    
    def save_json(self):
        output_filename = "webscraping_sync.json"
        with open(output_filename, "a", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)
        return "data saved in JSON file."

    def scrape_title(self):
        title_tag = self._tags('h1', 'my-16 text-4xl md:text-6xl md:my-20 font-bold')
        self.data['title'] = title_tag.text.strip() if title_tag else "عنوان یافت نشد"

    def scrape_teacher(self):
        teacher_tag = self._tags('a', 'underline text-blue text-xl font-semibold')
        self.data['master name'] = teacher_tag.text.strip() if teacher_tag else "نام استاد یافت نشد"
    
    def scrape_rate(self):
        rating_tag = self.soup.find('div', class_='flex items-center gap-10').find('span', class_='text-2xl font-medium')
        self.data['rate'] = rating_tag.text.strip() if rating_tag else "امتیاز یافت نشد"
    
    def scrape_student_count(self):
        students_tag = self.soup.find('div', class_='flex items-center gap-4').find('span', class_='text-xl font-semibold')
        self.data['student-count'] = students_tag.text.strip() if students_tag else "تعداد دانشجویان یافت نشد"

    def scrape_level(self):
        level_tag = self._tags('span', 'text-lg font-bold md:font-medium')
        self.data['level'] = level_tag.text.strip() if level_tag else "سطح دوره یافت نشد"
    

def scraping(scrape_course, url):
    logger = Logger()
    logger.start()

    try:
        scrape_course.set_headers(url)
        scrape_course.scrape_title()
        scrape_course.scrape_teacher()
        scrape_course.scrape_rate()
        scrape_course.scrape_student_count()
        scrape_course.scrape_level()
        scrape_course.save_json()
        logger.end("info", F"successfully scraped: {url}")
    except Exception as e:
        logger.end("error", f"scraping failed: {str(e)}")
        print(F"an error occured : {e}")
        return None
    
def client_code():
    total_logger = Logger()
    total_logger.start()
    urls = URL

    for url in urls:
        scrape_course = ScrapeCourseData()
        scraping(scrape_course, url)
    total_logger.end("Success", "ALL URLs SCRAPED ")
    print('data just saved into the Json file.')

if __name__ == "__main__":
    client_code()

