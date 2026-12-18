from playwright.sync_api import sync_playwright

def handle_response(response):
    if '/posts/1' in response.url:
        print('找到目标响应')
        print('状态码：',response.status)

        #解析json
        data = response.json()

        #提取数据
        print('标题：',data['title'])
        print('内容：',data['body'])

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        channel='msedge'
                                )
    page = browser.new_page()

    #监听响应
    page.on('response', handle_response)

    #访问测试接口
    page.goto('https://jsonplaceholder.typicode.com/posts/1')

    browser.close()