#自动爬取Books to Scrape 所有分页

from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        headless=False,
        channel='msedge'
    )
    page = browser.new_page()
    page.goto('https://books.toscrape.com/')
    all_books = []
    while True:
        #等待当前页面的书籍出现
        page.locator('article.product_pod').first.wait_for(
            state='visible'
        )

        #定位当前页所有书籍
        books = page.locator('article.product_pod')

        #提取当前页数据
        for book in books.all():
            name = book.locator('h3 a').get_attribute('title')
            price = book.locator('.price_color').inner_text()
            all_books.append({
                'name': name,
                'price': price
            })

        print('当前累计书籍数量：', len(all_books))

        #判断下一页是否存在
        next_button = page.locator('li.next a')
        if next_button.count()==0:
            break
        #点击下一页
        next_button.click()

    print('爬取完毕')
    print('爬取书籍总数量为：',len(all_books))

    browser.close()