import scrapy


class BooksSpider(scrapy.Spider):

    name = "books"

    allowed_domains = ["books.toscrape.com"]

    start_urls = [
        "https://books.toscrape.com/"
    ]

    def parse(self, response,page_number = 1):

        self.logger.info('爬虫程序启动')

        self.logger.info(f'正在爬取第{page_number}页')

        #获取当前页面的书
        books = response.css("article.product_pod")

        self.logger.info(f'本页找到{len(books)}本书')

        #遍历每一本书
        for book in books:

            #获取评分
            rating_class = book.css('p.star-rating::attr(class)').get()
            name = book.css("h3 a::attr(title)").get()
            price = book.css("p.price_color::text").get()
            link = book.css("h3 a::attr(href)").get()

            if not name or not price or not link:
                self.logger.warning("发现缺少必要信息的图书，跳过")

                continue

            yield {
                "name": name,
                "price": price,
                "link": response.urljoin(link),
                "rating": rating_class,
                'page': page_number
            }


        #获取下一页
        next_page = response.css("li.next a::attr(href)").get()

        #最多爬取3页
        if next_page:

            self.logger.info(f"准备爬取第{page_number+1}页")

            yield response.follow(
                next_page,
                callback=self.parse,
                cb_kwargs = {'page_number':page_number+1}
            )

        else:
            self.logger.info('分页爬取完毕')
#在终端输入：scrapy crawl books -O books.json，运行后，Scrapy 就会：1. 读取 start_urls。2. 访问图书网站。3. 获取网页响应。4. 自动调用 parse()。5. 提取书名、价格和链接。