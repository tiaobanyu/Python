import requests
from openpyxl import Workbook
import time

# 1. 设置 API 地址
url = 'https://jsonplaceholder.typicode.com/posts'

# 2. 创建 Excel 工作簿
wb = Workbook()
ws = wb.active
ws.title = '文章数据'

#3. 写入表头
ws.append(["文章编号", "用户编号", "标题", "内容"])

#4. 开始获取前三页
for page in range(1,4):
    print('正在获取第',page,'页')

    params = {
        '_page': page,
        '_limit': 10
    }
    try:
        response = requests.get(url, params, timeout=10)
        response.raise_for_status()
        # 解析jsonn
        data = response.json()

        # 提取文章信息
        for post in data:
            post_id = post['id']
            user_id = post['userId']
            title = post['title']
            body = post['body']

            # 保存到Excel
            ws.append(
                [
                    post_id,
                    user_id,
                    title,
                    body
                ]
            )
        #暂停一秒
        time.sleep(1)
    except requests.exceptions.RequestException as e:
        print("请求失败：", e)

#保存文件
wb.save('文章数据.xlsx')

print('爬取完毕')