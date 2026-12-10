import requests

#设置url地址
url = 'https://jsonplaceholder.typicode.com/comments'

#设置查询参数
params = {
    "postId" : 1
}

try:
    #发送get请求
    response = requests.get(url, params=params,timeout=10)
    #requests 会自动把参数拼接到 URL 中。https://jsonplaceholder.typicode.com/comments?postId=1

    #检查状态码
    response.raise_for_status()

    #获取json数据
    data = response.json()

    #遍历评论
    for comment in data:
        print("评论者:",comment['name'])
        print('内容:',comment['body'])
        print('-'*30)

except requests.exceptions.RequestException as e:
    print("请求失败：", e)