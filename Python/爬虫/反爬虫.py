from bs4 import BeautifulSoup
import requests
import time

#更规范的爬虫

url = 'https://books.toscrape.com/'
headers ={
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=5,
    )

    response.encoding = 'utf-8'
    #检查状态码
    response.raise_for_status()

    #解析网页
    soup = BeautifulSoup(response.text,'lxml')

    #提取书籍
    books = soup.select('#default > div > div > div > div > section > div:nth-child(2) > ol > li')
    for book in books:
        name = book.select_one('article > h3 > a').get_text()
        price = book.select_one('article > div.product_price > p.price_color').get_text()

        print("书名：", name)
        print("价格：", price)
        print("-" * 30)

    print('爬取完毕')

except requests.exceptions.Timeout:
    print("请求超时！")

except requests.exceptions.HTTPError as e:
    print("HTTP 错误：", e)

except requests.exceptions.RequestException as e:
    print("请求失败：", e)

# 控制请求节奏
time.sleep(2)