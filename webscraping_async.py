import aiohttp
from bs4 import BeautifulSoup
import json
import asyncio
from logger import Logger
from common import urls as URL
from common import BaseScraper

class ScrapeCourseAsync(BaseScraper):
    async def set_headers(self, url, session):
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        async with session.get(url, headers=headers) as response:
            response.raise_for_status()  # HTTP Errors
            html = await response.text()
            self.soup = BeautifulSoup(html, 'html.parser')
            self.data['url'] = url   

    def save_json(self):
        output_filename = "webscraping_async.json"
        with open(output_filename, "a", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)
        return "data saved in JSON file."


async def scraping(scrape_course, url, session):
    logger = Logger()
    logger.start()

    try:
        await scrape_course.set_headers(url, session)
        scrape_course.scrape_title()
        scrape_course.scrape_teacher()
        scrape_course.scrape_rate()
        scrape_course.scrape_student_count()
        scrape_course.scrape_level()
        scrape_course.save_json()
        logger.end("info", f"successfully scraped: {url}")
    except Exception as e:
        logger.end("error", f"scraping failed for {url}: {str(e)}")
        print(f"an error occurred for {url}: {e}")
        return None


async def scrape_all_urls(urls):
    async with aiohttp.ClientSession() as session:
        tasks = []
        for url in urls:
            scrape_course = ScrapeCourseAsync()
            task = asyncio.create_task(scraping(scrape_course, url, session))
            tasks.append(task)
        
        # Wait for all tasks to complete
        await asyncio.gather(*tasks)


async def client_code():
    total_logger = Logger()
    total_logger.start()

    urls = URL

    await scrape_all_urls(urls)
    
    total_logger.end("Success", "ALL URLs SCRAPED ")
    print('Data just saved into the JSON file.')


if __name__ == "__main__":
    asyncio.run(client_code())

