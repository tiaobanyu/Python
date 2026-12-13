# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
from scrapy.exceptions import DropItem


class BookspiderPipeline:
    def process_item(self, item,spider):
        #清理书名两端的空格
        item['name'] = item["name"].strip()

        #去掉价格前面的货币符号
        item['price'] = item['price'].replace('£','').strip()

        # 将价格字符串转换为浮点数
        try:
            item['price'] = float(item['price'])
        except ValueError:

            spider.logger.warning(f'价格转换失败,丢弃数据:{item['price']}')

            raise DropItem("无效价格")

        #清理评分
        rating= item['rating'].replace('star-rating','')
        item['rating'] = rating.strip()
        dict_rating = {
            'One':1,
            'Two':2,
            'Three':3,
            'Four':4,
            'Five':5,
        }
        item['rating'] = dict_rating[item['rating']]

        # 将处理后的数据交回 Scrapy
        return item