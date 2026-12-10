import requests

session = requests.Session()

url = "https://books.toscrape.com/"

# 第一次请求
response1 = session.get(url, timeout=10)

print("第一次请求：")
print(response1.status_code)

# 第二次请求
response2 = session.get(url, timeout=10)

print("第二次请求：")
print(response2.status_code)

# 查看 Cookie
print("保存的 Cookie：")
print(session.cookies)