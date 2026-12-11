# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class BookspiderPipeline:
    def process_item(self, item,spider):
        #清理书名两端的空格
        item['name'] = item["name"].strip()

        #去掉价格前面的货币符号
        item['price'] = item['price'].replace('£','')

        #将价格字符串转换为浮点数
        item['price'] = float(item['price'])

        # 将处理后的数据交回 Scrapy
        return item