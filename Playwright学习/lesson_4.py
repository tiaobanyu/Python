#模拟一个网站的登录流程
#<input id="username" type="text">
#<input id="password" type="password">
#<button id="login">登录</button>


from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        channel="msedge"
    )

    page = browser.new_page()

    page.goto("https://example.com/login")

    # 输入账号
    page.locator("#username").fill("你的账号")

    # 输入密码
    page.locator("#password").fill("你的密码")

    # 点击登录
    page.locator("#login").click()

    browser.close()