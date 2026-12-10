import json
import requests

url = 'https://jsonplaceholder.typicode.com/posts/1'

response = requests.get(url,timeout=5)

#检查是否成功
response.raise_for_status()

#直接将返回的 JSON 转换成 Python 数据
data = response.json()

#提取数据
print("标题：",data['title'])
print('内容：',data['body'])