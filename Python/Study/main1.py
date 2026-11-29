dict1 = {}
while True:
    print("1.添加购物车")
    print("2.修改购物车")
    print("3.删除购物车")
    print("4.查询购物车")
    print("5.退出购物车")
    print("请输入要进行的操作：")
    i = int(input())
    match i:
        case 1:
            print("请输入要添加的物品名称,价格以及数量")
            good = input()
            pri = int(input())
            n = int(input())
            if good in dict1:
                print("商品已经存在")
            else:
                dict1[good] = {"price": pri, "number": n}
                print("添加完毕")
        case 2:
            good = input("请输入要修改的的物品：")
            pri = int(input("请输入最新的价格："))
            n = int(input("请输入最新的数量:"))
            if good not in dict1:
                print("商品不存在请重新选择")
            else:
                dict1[good] = {"price": pri, "number": n}
                print("修改成功")
        case 3:
            good = input("请输入要删除的物品：")
            if good not in dict1:
                print("商品不存在请重新选择")
            else:
                del dict1[good]
                print("删除成功")
        case 4:
            for item in dict1.items():
                inf = item[1]
                print(f"商品名称：{item[0]},商品价格：{inf["price"]}，商品数量：{inf["number"]}")
        case 5:
            print("退出成功")
            break
        case _:
            print("非法操作，不支持")