import scrapy


class BooksSpider(scrapy.Spider):

    name = "books"

    allowed_domains = ["books.toscrape.com"]

    start_urls = [
        "https://books.toscrape.com/"
    ]

    def parse(self, response):

        books = response.css("article.product_pod")

        for book in books:

            yield {
                "name": book.css("h3 a::attr(title)").get(),

                "price": book.css(".price_color::text").get(),

                "link": response.urljoin(
                    book.css("h3 a::attr(href)").get()
                )
            }
#在终端输入：scrapy crawl books -O books.json，运行后，Scrapy 就会：1. 读取 start_urls。2. 访问图书网站。3. 获取网页响应。4. 自动调用 parse()。5. 提取书名、价格和链接。