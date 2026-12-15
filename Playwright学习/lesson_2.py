from urllib.parse import urljoin
from playwright.sync_api import sync_playwright


url = 'https://books.toscrape.com/'
with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        channel = 'msedge'
                                )
    page = browser.new_page()
    page.goto('https://books.toscrape.com/')
    books  = page.locator('article.product_pod')
    print('书籍数量：',books.count())

    for i in range(books.count()):
        book = books.nth(i)#nth()定位指定索引的元素
        #提取姓名
        name = book.locator('h3 a').get_attribute('title')
        #提取价格
        price = book.locator('.price_color').inner_text()
        #提取详情页链接
        link = book.locator('h3 a').get_attribute('href')
        book_url = urljoin(url,link)
        #提取评分
        rating = book.locator('.star-rating').get_attribute('class')
        book_rating = rating.split()[-1]#`rating.split()`：按空格把字符串切成列表.`[-1]`：取列表最后一个元素。

        print('书名：',name)
        print('价格：',price)
        print('链接：',book_url)
        print('评分：',book_rating)
        print('-'*40)

    browser.close()