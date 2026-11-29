def cal(*args: tuple[str,float,int],coupon=0,score=0,express=0.0) -> float:
    """
    根据传入的商品信息（商品名，价格，数量），优惠（优惠券，积分抵扣），运费信息计算订单总金额
    :param args: 商品信息（商品名，价格，数量）
    :param coupon: 优惠券
    :param score: 积分
    :param express: 运费信息
    :return: 订单总金额
    """
    sum_price = [goods[1]*goods[2] for goods in args]
    total_price = sum(sum_price)
    if total_price>=5000 and coupon<=total_price:
        total_price = total_price-coupon
    if total_price >= 5000 and score//100<=total_price:
        total_price -=score//100
    total_price+=express
    return total_price
result=cal(("王可",3,78),("鼠标",7,100),("键盘",2,80),coupon=600,score=500,express=30)
print(result)