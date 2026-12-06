import time
from openpyxl import Workbook
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://themoviesdb.org/en/movies/?sort=vote_average.desc&show_me=everything&year=&vote_min="
url2 = 'https://themoviesdb.org/en/movies/?sort=vote_average.desc&page=2'
url3 = 'https://themoviesdb.org/en/movies/?sort=vote_average.desc&page=3'
url4 = 'https://themoviesdb.org/en/movies/?sort=vote_average.desc&page=4'


def catch_movie(url_movie, row):
    response = requests.get(
        url_movie,
        timeout=(30, 60),
        headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()
    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.text, "lxml")

    movie = soup.select_one("body > main > section > div > div > article")
    if movie is None:
        raise ValueError("详情页没有找到预期的 article 容器")

    genres = movie.select("div.detail-meta > span.detail-meta__genres > a")
    movie_type = ", ".join(tag.get_text(strip=True) for tag in genres)

    time_tag = movie.select_one("h1 > span > a")
    r_time = time_tag.get_text(strip=True) if time_tag else ""

    language_tag = soup.select_one("#facts > dl > div:nth-child(2) > dd")
    language = language_tag.get_text(strip=True) if language_tag else ""

    score_tag = movie.select_one("div.detail-actions > div")
    score = score_tag.get_text(" ", strip=True) if score_tag else ""

    # 把详情字段加到当前电影行
    row.extend([r_time, movie_type, language, score])


response = requests.get(
    url4,
    timeout=(30, 60),
    headers={"User-Agent": "Mozilla/5.0"}
)
response.raise_for_status()
response.encoding = response.apparent_encoding
soup = BeautifulSoup(response.text, "lxml")

movies = soup.select("body > main > section article")
data = []

for movie in movies:
    name_tag = movie.select_one("a > strong")
    link_tag = movie.select_one("a[href]")

    if not name_tag or not link_tag:
        continue

    movie_url = urljoin(url4, link_tag["href"])
    row = [name_tag.get_text(strip=True), movie_url]
    data.append(row)

    print("正在请求：", movie_url)
    try:
        catch_movie(movie_url, row)
    except (requests.exceptions.RequestException, ValueError) as e:
        print("详情获取失败：", e)
        row.extend(["", "", "", ""])

    time.sleep(1)  # 请求之间稍作停顿

print("找到电影：", len(data))

wb = Workbook()
ws = wb.active
ws.title = "电影信息"
ws.append(["电影名称", "链接", "上映时间", "类型", "语言", "评分"])

for item in data:
    ws.append(item)

wb.save("movies4.xlsx")
print(f"处理完成，保存了 {len(data)} 条数据")