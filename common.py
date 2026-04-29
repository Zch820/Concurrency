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
from bs4 import BeautifulSoup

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



# urls = [
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D8%B7%D8%B1%D8%A7%D8%AD%DB%8C-%D8%B3%D8%B1%D9%88%DB%8C%D8%B3-fastapi-mk10645/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D9%85%D8%A8%D8%A7%D9%86%DB%8C-%D9%87%D9%88%D8%B4-%D9%85%D8%B5%D9%86%D9%88%D8%B9%DB%8C-%DB%8C%D8%A7%D8%AF%DA%AF%DB%8C%D8%B1%DB%8C-%D9%85%D8%A7%D8%B4%DB%8C%D9%86-mk3585/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D9%BE%D8%B1%D8%AF%D8%A7%D8%B2%D8%B4-%D8%AA%D8%B5%D9%88%DB%8C%D8%B1-%D8%A8%DB%8C%D9%86%D8%A7%DB%8C%DB%8C-%D9%85%D8%A7%D8%B4%DB%8C%D9%86-opencv-mk1664/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D8%B7%D8%B1%D8%A7%D8%AD%DB%8C-%D9%81%D8%B1%D9%88%D8%B4%DA%AF%D8%A7%D9%87-%D8%AC%D9%86%DA%AF%D9%88-mk5631/",
    #     "https://maktabkhooneh.org/course/%D8%B4%DB%8C%D8%A1-%DA%AF%D8%B1%D8%A7%DB%8C%DB%8C-%D9%BE%D8%A7%DB%8C%D8%AA%D9%88%D9%86-mk2032/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D8%B3%D8%A7%D8%AE%D8%AA-%D8%B1%D8%A8%D8%A7%D8%AA-%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85-%D9%BE%D8%A7%DB%8C%D8%AA%D9%88%D9%86-mk7147/",
    #     "https://maktabkhooneh.org/course/%DB%8C%D8%A7%D8%AF%DA%AF%DB%8C%D8%B1%DB%8C-%D8%B9%D9%85%DB%8C%D9%82-%D8%AA%D9%86%D8%B3%D9%88%D8%B1%D9%81%D9%84%D9%88-%DA%A9%D8%B1%D8%A7%D8%B3-mk1446/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D9%BE%D8%B1%D8%AF%D8%A7%D8%B2%D8%B4-%D8%B3%DB%8C%DA%AF%D9%86%D8%A7%D9%84-%D9%BE%D8%A7%DB%8C%D8%AA%D9%88%D9%86-mk10028/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-150-%D8%AA%D9%85%D8%B1%DB%8C%D9%86-%D9%BE%D8%A7%DB%8C%D8%AA%D9%88%D9%86-%D9%85%D8%A8%D8%AA%D8%AF%DB%8C-%D8%AD%D8%B1%D9%81%D9%87-mk6552/",
    #     "https://maktabkhooneh.org/course/%DB%8C%D8%A7%D8%AF%DA%AF%DB%8C%D8%B1%DB%8C-%D9%85%D8%A7%D8%B4%DB%8C%D9%86-%D9%85%D9%87%D9%86%D8%AF%D8%B3%DB%8C-%D9%87%D9%88%D8%B4-%D9%85%D8%B5%D9%86%D9%88%D8%B9%DB%8C-%D9%BE%D8%A7%DB%8C%D8%AA%D9%88%D9%86-mk13220/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%DA%AF%D9%88%D9%84%D9%86%DA%AF-go-complete-guide-mk5621/",
    #     "https://maktabkhooneh.org/course/%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D9%87-%D9%86%D9%88%DB%8C%D8%B3%DB%8C-%D8%B2%D8%A8%D8%A7%D9%86-go-mk1501/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D8%B2%D8%A8%D8%A7%D9%86-%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D9%87-%D9%86%D9%88%DB%8C%D8%B3%DB%8C-golang-mk732/",
    #     "https://maktabkhooneh.org/course/%DA%A9%D8%A7%D8%B1%DA%AF%D8%A7%D9%87-%D8%AF%D8%A7%D8%AF%D9%87-%DA%A9%D8%A7%D9%88%DB%8C-%D8%B5%D9%88%D8%B1%D8%AA-%D8%B9%D9%85%D9%84%DB%8C-%D9%BE%D8%A7%DB%8C%D8%AA%D9%88%D9%86-mk2552/",
    #     "https://maktabkhooneh.org/course/%DB%8C%D8%A7%D8%AF%DA%AF%DB%8C%D8%B1%DB%8C-%D9%85%D8%A7%D8%B4%DB%8C%D9%86-%D9%85%D9%87%D9%86%D8%AF%D8%B3%DB%8C-%D9%87%D9%88%D8%B4-%D9%85%D8%B5%D9%86%D9%88%D8%B9%DB%8C-%D9%BE%D8%A7%DB%8C%D8%AA%D9%88%D9%86-mk13220/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D8%B9%D9%84%D9%85-%D8%AF%D8%A7%D8%AF%D9%87-data-science-mk5605/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D8%B1%D8%A7%DB%8C%DA%AF%D8%A7%D9%86-%D8%AF%D8%B1%DA%A9-%D9%85%D9%82%D8%AF%D9%85%D8%A7%D8%AA%DB%8C-%D8%B4%D8%A8%DA%A9%D9%87-mk1005/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D8%A7%D8%B5%D9%88%D9%84-%D8%B4%D8%A8%DA%A9%D9%87-network-mk386/",
    #     "https://maktabkhooneh.org/course/%D8%A2%D9%85%D9%88%D8%B2%D8%B4-%D8%A7%D9%86%DA%AF%D9%84%DB%8C%D8%B3%DB%8C-%D9%85%D9%82%D8%AF%D9%85%D8%A7%D8%AA%DB%8C-a1-mk11590/",
    # ]