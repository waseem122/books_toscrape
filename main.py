import requests, re
import pandas as pd
from bs4 import BeautifulSoup

def scrape_books():
    res = requests.get('https://books.toscrape.com/')
    if res.status_code==200:
        soup = BeautifulSoup(res.content, 'html.parser')
        print(soup.title)

    else:
        print('page is not found')

scrape_books()