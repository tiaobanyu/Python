def s(r):
    """
    根据半径计算圆形面积
    :param r:半径
    :return: 圆形的面积
    """
    return 3.14*r*r

print(s(10))

def hui(str):
    return str == str[::-1]

def sec_to_hms(total_sec):
    # 计算小时
    hour = total_sec // 3600
    # 扣除小时后剩下的秒
    remain = total_sec % 3600
    # 计算分钟
    minute = remain // 60
    # 剩余秒数
    second = remain % 60
    return hour, minute, second

def cal_score(score_list):
    """
    计算传入分数的最高分，最低分和平均分
    :param score_list:分数列表
    :return:最高分，最低分，平均分
    """
    max_s = max(score_list)
    min_s = min(score_list)
    avg_s = round(sum(score_list)/len(score_list),1)
    return max_s,min_s,avg_s

s_list = [111,222,333,999]
ma_s,mi_s,av_s=cal_score(s_list)
print("最高分为：",ma_s)
print("最低分为：",mi_s)
print("平均分为：",av_s)

def jc(n):
    if n==1:
        return 1
    else:
        return n*jc(n-1)
result = jc(10)
print(result)