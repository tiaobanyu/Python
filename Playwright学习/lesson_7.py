import openpyxl
from openpyxl.workbook import Workbook
from playwright.sync_api import sync_playwright
from urllib.parse import urljoin

#评分转换为字典
rating_dic = {
    'One':1,
    'Two':2,
    'Three':3,
    'Four':4,
    'Five':5
}
#保存所有书籍
all_books = []

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        channel='msedge'
    )
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://books.toscrape.com/')

    while True:
        #等待书籍出现
        page.locator('article.product_pod').first.wait_for(state='visible')
        #获取当前页面所有书籍
        books = page.locator('article.product_pod')
        for book in books.all():
            name = book.locator('h3 a').get_attribute('title')
            price_text = book.locator('.price_color').inner_text()
            price = float(price_text.replace("£", ""))
            rating_class = book.locator('.star-rating').get_attribute('class')or''
            rating_word = rating_class.split()[-1]
            rating = rating_dic[rating_word]
            href = book.locator('h3 a').get_attribute('href')
            link = urljoin('https://books.toscrape.com', href)

            all_books.append({
                'name':name,
                'price':price,
                'rating':rating,
                'link':link
            })

        #判断下一页是否存在
        next_button = page.locator('li.next a')
        if next_button.count()==0:
            break
        next_button.click()
        page.wait_for_load_state('networkidle')

    browser.close()

#创建Excel
wb = Workbook()
ws = wb.active
ws.title = 'Books'
#写入表头
ws.append(["书名", "价格（英镑）", "评分", "详情链接"])
for book in all_books:
    ws.append([
        book["name"],
        book["price"],
        book["rating"],
        book["link"]
    ])

# 设置列宽
ws.column_dimensions["A"].width = 45
ws.column_dimensions["B"].width = 18
ws.column_dimensions["C"].width = 12
ws.column_dimensions["D"].width = 70

# 保存 Excel
wb.save("books.xlsx")

print("采集完成！")
print("总共采集书籍：", len(all_books))