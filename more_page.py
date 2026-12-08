import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from openpyxl import Workbook

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

#设置第一页地址
url = 'https://books.toscrape.com/catalogue/page-1.html'

#创建保存图书的列表
books = []

#设置爬取页数
for page in range(2):
    print(f"正在爬取第{page+1}页")

    #发送请求
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    #解析页面
    soup = BeautifulSoup(response.text, 'lxml')

    book_list = soup.select('#default > div > div > div > div > section > div:nth-child(2) > ol > li')
    for book in book_list:
        name = book.select_one('article > h3 > a').get_text()
        books.append(name)

    #找到下一页
    next_url = soup.select_one('#default > div > div > div > div > section > div:nth-child(2) > div > ul > li.next > a')

    if next_url:
        next_url = next_url.get('href')
        next_page = urljoin(url,next_url)
    else:
        break
    url = next_page

wb = Workbook()
ws = wb.active
ws.title = '图书信息'
ws.append(['图书名称'])

for item in books:
    ws.append([item])

wb.save('book_name.xlsx')
print("总共爬取：", len(books), "本书")