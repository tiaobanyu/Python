import requests
from bs4 import BeautifulSoup

# 1. 设置网址
url = "https://books.toscrape.com/"

# 2. 发送请求
response = requests.get(url, timeout=10)

# 3. 检查请求是否成功
response.raise_for_status()

# 4. 解析网页
soup = BeautifulSoup(response.text, "lxml")

# 5. 查找全部图书
books = soup.select("article.product_pod")

# 6. 遍历图书
for book in books:

    # 获取书名
    name = book.h3.a["title"]

    # 获取价格
    price = book.select_one(".price_color").text

    # 输出信息
    print("书名：", name)
    print("价格：", price)
    print("-" * 30)