from playwright.sync_api import sync_playwright

#利用Playwright爬取训练网站的书籍数据
with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        channel = "msedge"
    )
    page = browser.new_page()
    page.goto("https://books.toscrape.com/")
    books = page.locator('article.product_pod')
    print('书籍数量:',books.count())
    for book in books.all():
        name = book.locator('h3 a').get_attribute('title')
        price = book.locator('.price_color').inner_text()
        print('书名：',name)
        print('价格：',price)
        print('-'*30)

    browser.close()