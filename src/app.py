import requests
import time
import logging
from bs4 import BeautifulSoup

logging.basicConfig(level = logging.debug, 
            format = "%(asctime)s - %(levelname)s - %(message)s",
            handlers = [
                logging.FileHandler("scraping.log"),  # Log to file
                logging.StreamHandler()               # Also print to console
            ])

def get_web_page_source(url, reties = 3, delay = 2):
    logging.info(f"get content of page {url}")
    for attempt in range(1, reties + 1):
        try:
            r = requests.get(url)
            if r.status_code == 200:
                logging.info(f"page content fetched successfully on {attempt} attempt.")
                return r.text
            logging.warning(f"attempt {attempt} failed!, status code {r.status_code}")
        except requests.RequestException as e:
            logging.error(f"attempt {attempt} failed!, Exeption: {e}")
        if attempt < reties:
            logging.info(f"retry in {delay} secounds.")
            time.sleep(delay)
    logging.error(f"Faild to fetch page ofter {attempt} attemps")
    return None

def get_categories(html_doc):
    soup = BeautifulSoup(html_doc, 'html.parser')
    list_items = soup.select("#default > div > div > div > aside > div.side_categories > ul > li > ul > li")
    logging.info(f"Read {len(list_items)} list items.")
    logging.debug(f"The first list item {list_items[0]}")
    for list_item in list_items:
        yield (list_item.text.strip(), list_item.get("href"))
    
    

if __name__ == "__main__":
    get_web_page_source("https://google.com")