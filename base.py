import requests
import re
import chompjs
import json
from bs4 import BeautifulSoup

url = "https://piccache.cnki.net/kdn/index/kns8s/nvsmscripts/min/nranking.min.js?v=12.9"

headers ={
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url,headers = headers,timeout = 15)
response.raise_for_status()
response.encoding = response.apparent_encoding

match = re.search(
    r"articleRecommendweek\s*=\s*(\[.*?\])\s*,\s*articleRecommendmonth",
    response.text,
    re.S,
)
if not match:
    raise RuntimeError('没有找到 articleRecommendweek 数组，脚本内容可能已更新')

papers = chompjs.parse_js_object(match.group(1))

result = []

for paper in papers:
    title =  paper.get('title')
    source =  paper.get('source')
    firstAuthor =  paper.get('firstAuthor')
    titleLink = paper.get('titleLink')
    #获取文献摘要
    title_response = requests.get(titleLink,timeout = 15)
    title_response.raise_for_status()
    soup = BeautifulSoup(title_response.text, 'lxml')#解析页面
    paper_abstract = soup.select_one('#abstract_text').get('text')

    result.append({
        'title': title,
        'source': source,
        'firstAuthor': firstAuthor,
        'paper_abstract': paper_abstract,
        'titleLink': titleLink,
    })


with open('result.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=4)

print(f"已保存 {len(result)} 条榜单数据到 result.json")