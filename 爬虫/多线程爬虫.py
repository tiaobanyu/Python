import requests
from concurrent.futures import ThreadPoolExecutor ,as_completed



#定义一个函数：获取一篇文章
def get_post(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url,timeout=5)
    response.raise_for_status()
    data = response.json()
    return data

#创建线程池，最多同时运行 3 个线程
with ThreadPoolExecutor(max_workers=3) as executor:
    #提交5个任务
    futures = []

    for post_id in range(1,6):
        future = executor.submit(get_post,post_id)
        futures.append(future)

    #获取已经完成的任务
    for future in as_completed(futures):
        try:
            data = future.result()

            print('文章ID：',data['id'])
            print('文章标题：',data['title'])
            print('-'*30)

        except Exception as e:
            print('请求失败')