from openpyxl import Workbook

# 创建一个工作簿
wb = Workbook()

# 获取默认工作表
ws = wb.active

# 设置工作表名称
ws.title = "图书信息"

# 写入表头
ws.append(["书名", "价格", "作者"])

# 写入图书数据
ws.append(["Python入门教程", 39.9, "张三"])
ws.append(["Python爬虫实战", 49.9, "李四"])
ws.append(["数据分析基础", 29.9, "王五"])

# 保存文件
wb.save("books.xlsx")

print("Excel保存成功！")