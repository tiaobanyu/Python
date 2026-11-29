student = {}
while True:
    print("""
    1.添加学生信息
    2.修改学生信息
    3.删除学生信息
    4.查询学生信息
    5.列出所有学生
    6.统计班级成绩
    7.退出系统
    """)
    cho = int(input("请输入要进行的操作："))
    match cho:
        case 1:
            name = input("请输入姓名：")
            chi_score = int(input("请输入语文成绩："))
            math_score = int(input("请输入数学成绩："))
            eng_score = int(input("请输入英语成绩："))
            if name in student:
                print("该学生已存在")
            else:
                student[name] = {"math":math_score,"chi":chi_score,"eng":eng_score}
                print("添加成功")
        case 2:
            name = input("请输入姓名：")
            if name not in student:
                print("该学生不存在")
            else:
                chi_score = int(input("请输入修改后的语文成绩："))
                math_score = int(input("请输入修改后的数学成绩："))
                eng_score = int(input("请输入修改后的英语成绩："))
                student[name] = {"math": math_score, "chi": chi_score, "eng": eng_score}
                print("修改成功")
        case 3:
            name = input("请输入要删除学生的姓名：")
            if name not in student:
                print("该学生不存在")
            else:
                del student[name]
        case 4:
            name = input("请输入要查询学生的姓名：")
            if name not in student:
                print("该学生不存在")
            else:
                score = student[name]
                print(f"该学生语文成绩为：{score[0]},数学成绩为{score[1]}，英语成绩为{score[2]}")
        case 5:
            for stu in student.items():
                inf = stu[1]
                print(f"{stu[0]}的语文成绩为{inf["chi"]}，数学成绩为：{inf["math"]}，英语成绩为：{inf["eng"]}")
        case 6:
            if not student:
                print("系统中暂无学生信息，请先添加学生 ~")
            # 初始化统计变量
            chinese_scores = []
            math_scores = []
            english_scores = []
            # 收集所有成绩
            for student_name, scores in student.items():
                chinese_scores.append(scores['chi'])
                math_scores.append(scores['math'])
                english_scores.append(scores['eng'])
                # 计算最高分、最低分、平均分
            chinese_max = max(chinese_scores)
            chinese_min = min(chinese_scores)
            chinese_avg = sum(chinese_scores) / len(chinese_scores)

            math_max = max(math_scores)
            math_min = min(math_scores)
            math_avg = sum(math_scores) / len(math_scores)

            english_max = max(english_scores)
            english_min = min(english_scores)
            english_avg = sum(english_scores) / len(english_scores)
            # 找出最高分和最低分的学生
            chi_max_name = [name for name,score in student.items() if score['chi'] == chinese_max]
            chinese_min_students = [name for name, scores in student.items() if scores['chi'] == chinese_min]

            math_max_students = [name for name, scores in student.items() if scores['math'] == math_max]
            math_min_students = [name for name, scores in student.items() if scores['math'] == math_min]

            english_max_students = [name for name, scores in student.items() if scores['eng'] == english_max]
            english_min_students = [name for name, scores in student.items() if scores['eng'] == english_min]

            # 输出统计结果
            print("===== 班级成绩统计 =====")
            print(f"语文 - 最高分: {chinese_max}, 最低分: {chinese_min}, 平均分: {chinese_avg:.2f}")
            print(f"     最高分学生: {chi_max_name}")
            print(f"     最低分学生: {chinese_min_students}")

            print(f"数学 - 最高分: {math_max}, 最低分: {math_min}, 平均分: {math_avg:.2f}")
            print(f"     最高分学生: {math_max_students}")
            print(f"     最低分学生: {math_min_students}")

            print(f"英语 - 最高分: {english_max}, 最低分: {english_min}, 平均分: {english_avg:.2f}")
            print(f"     最高分学生: {english_max_students}")
            print(f"     最低分学生: {english_min_students}")
            print("========================")
        case 7:
            print("退出成功")
            break
        case _:
            print("非法操作，请重新输入")
