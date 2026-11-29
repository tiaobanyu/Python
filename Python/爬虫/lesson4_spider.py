import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook

url = "https://books.toscrape.com/"

#发送请求
response = requests.get(url,timeout=10)
response.encoding = 'utf-8'

#检查是否成功
response.raise_for_status()

#解析网页
soup = BeautifulSoup(response.text,'lxml')

#查找全部图书
books = soup.select('article.product_pod')

#创建数据列表
data = []

#获取全部数据
for book in books:
    name = book.h3.a['title']
    price = book.select_one('.price_color').text
    link = book.h3.a['href']
    data.append([name,price,link])

#创建工作簿
wb = Workbook()
ws = wb.active
ws.title = "图书信息"

#写入表头
ws.append(["书名",'价格','链接'])

#写入图书信息
for item in data:
    ws.append(item)

#设置列宽
ws.column_dimensions['A'].width = 40
ws.column_dimensions['B'].width = 15
ws.column_dimensions['C'].width = 70

#写入csv文件
wb.save('图书信息.xlsx')

print('爬取完成')
print(f'一共获取图书{len(data)}本')