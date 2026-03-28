import requests, re
import pandas as pd
from bs4 import BeautifulSoup
from openpyxl.workbook import Workbook
import db

def scrape_books():
    list_books_title = []
    list_books_price = []
    res = requests.get('https://books.toscrape.com/')
    if res.status_code==200:
        soup = BeautifulSoup(res.content, 'html.parser')
        print(soup.title.text.strip())
        book_title = soup.css.select('a[title]')
        book_price = soup.css.select('p[class = "price_color"]')
        for a, b in zip(book_title, book_price):
            list_books_title.append(a['title'])
            list_books_price.append(b.text.replace('\n', ''))
        
        # print(book_title)
        return list_books_title, list_books_price

    else:
        print('page is not found')

def make_df(list_title, list_price):
    df = pd.DataFrame({'Name': list_title, 'Price': list_price})
    print(df) 
    df.to_excel('books.xlsx')       

if __name__ == '__main__':

    list_title, list_price = scrape_books()
    make_df(list_title, list_price)
    # db.db_data()