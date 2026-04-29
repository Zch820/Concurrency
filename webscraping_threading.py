import requests
from bs4 import BeautifulSoup
import json
from logger import Logger
import threading
from common import urls as URL
from common import BaseScraper


class ScrapeCourseThreading(BaseScraper):
    def set_headers(self, url):
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        self.soup = BeautifulSoup(response.text, 'html.parser')
        self.data['url'] = url

    def save_json(self, lock):
        output_filename = "webscraping_threading.json"
        with lock:
            with open(output_filename, "a", encoding="utf-8") as f:
                json.dump(self.data, f, ensure_ascii=False, indent=4)


def scraping(url, lock):
    logger = Logger()
    logger.start()
    scrape_course = ScrapeCourseThreading()
     
    try:
        scrape_course.set_headers(url)
        scrape_course.scrape_title()
        scrape_course.scrape_teacher()
        scrape_course.scrape_rate()
        scrape_course.scrape_student_count()
        scrape_course.scrape_level()
        scrape_course.save_json(lock)
        logger.end("info", f"successfully scraped: {url}")
    except Exception as e:
        logger.end("error", f"scraping failed: {str(e)}")
        print(f"An error occurred for {url}: {e}")


def client_code():
    total_logger = Logger()
    total_logger.start()
    urls = URL
    
    file_lock = threading.Lock()

    threads = []
    for url in urls:
        thread = threading.Thread(target=scraping, args=(url, file_lock))
        thread.start()
        threads.append(thread)
    
    
    # waiting for all threads
    for thread in threads:
        thread.join()
    
    total_logger.end("Success", "ALL URLs SCRAPED ")


if __name__ == "__main__":
    client_code()

