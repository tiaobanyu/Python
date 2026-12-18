from playwright.sync_api import sync_playwright

def handle_response(response):
    print("响应地址：", response.url)
    print("状态码：", response.status)

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        channel="msedge"
    )

    page = browser.new_page()

    page.on("response", handle_response)

    page.goto("https://books.toscrape.com/")

    browser.close()