from openpyxl import Workbook
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://themoviesdb.org/en/movies/?sort=vote_average.desc&show_me=everything&year=&vote_min="
m_url = 'https://themoviesdb.org/'

#爬取电影详情数据
def catch_movie(url_movie,data_movie):
    response = requests.get(url_movie,timeout=60,headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()
    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.text, "lxml")
    movie = soup.select_one('body > main > section > div > div > article')

    # 类型可能有多个，分别取出后合并
    genres = movie.select("div.detail-meta > span.detail-meta__genres > a")
    movie_type = ", ".join(tag.get_text(strip=True) for tag in genres)

    r_time = movie.select_one('h1 > span > a').get_text(strip=True)
    language = soup.select_one('#facts > dl > div:nth-child(2) > dd').get_text(strip=True)
    score = movie.select_one('div.detail-actions > div').get_text(strip=True)
    data_movie.extend([r_time,movie_type,language,score])

response = requests.get(
    url,
    timeout=60,
    headers={"User-Agent": "Mozilla/5.0"}
)
response.raise_for_status()
response.encoding = response.apparent_encoding

soup = BeautifulSoup(response.text, "lxml")

#获取容器
movies = soup.select("body > main > section article")

data = []

for movie in movies:
    name_tag = movie.select_one("a > strong")
    link_tag = movie.select_one("a[href]")

    if name_tag and link_tag:
        data.append([name_tag.get_text(strip=True), link_tag["href"]])
        movie_url = urljoin(m_url, link_tag["href"])
        catch_movie(movie_url, data)

print("找到电影：", len(data))

wb = Workbook()
ws = wb.active
ws.title = "电影信息"
ws.append(["电影名称",'链接','上映时间','类型','语言','评分'])

for item in data:
    ws.append(item)

wb.save("movies.xlsx")
print(f"爬取成功，保存了 {len(data)} 条数据")