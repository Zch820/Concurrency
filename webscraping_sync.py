import requests
from bs4 import BeautifulSoup
import json
from logger import Logger
from common import urls as URL
from common import BaseScraper


class ScrapeCourseSync(BaseScraper):
    def set_headers(self, url):
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # HTTP Errors
        self.soup = BeautifulSoup(response.text, 'html.parser')
        self.data['url'] = url

    def save_json(self):
        output_filename = "webscraping_sync.json"
        with open(output_filename, "a", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)
        return "data saved in JSON file."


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
        scrape_course = ScrapeCourseSync()
        scraping(scrape_course, url)
    total_logger.end("Success", "ALL URLs SCRAPED ")
    print('data just saved into the Json file.')


if __name__ == "__main__":
    client_code()

