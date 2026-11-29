class Student:
    def __init__(self,name,ch_score,math_score,eng_score):
        self.name = name
        self.ch_score = ch_score
        self.math_score = math_score
        self.eng_score = eng_score

    def update(self,chinese = None,math = None,english = None):
       if chinese is not None :
           self.ch_score = chinese
       if math is not None :
           self.math_score = math
       if english is not None:
           self.eng_score = english

    def __str__(self) -> str:
        return f"姓名:{self.name}|语文:{self.ch_score}|数学:{self.math_score}|英语:{self.eng_score}|总分:{self.ch_score+self.math_score+self.eng_score}"

stu = []
while True:
    print("""
0.退出系统
1.添加学生成绩
2.修改学生成绩
3.删除学生成绩
4.查询指定学生成绩
5.展示全部学生成绩""")
    cho = int(input("请输入要进行的操作："))
    try:
        match cho:
            case 1:
                s_name = input("请输入学生姓名：")
                for s in stu:
                    if s.name == s_name:
                        print("学生已存在，添加失败")
                        break
                else:
                    s_c_score = int(input("请输入语文成绩："))
                    s_m_score = int(input("请输入数学成绩："))
                    s_e_score = int(input("请输入英语成绩："))
                    stu.append(Student(s_name, s_c_score, s_m_score, s_e_score))
                    print("添加成功")
            case 2:
                s_name = input("请输入要修改学生姓名：")
                for s in stu:
                    if s.name == s_name:
                        s_c_score = int(input("请输入修改后语文成绩："))
                        s_m_score = int(input("请输入修改后数学成绩："))
                        s_e_score = int(input("请输入修改后英语成绩："))
                        s.update(s_c_score, s_m_score, s_e_score)
                        print("修改成功")
                        break
                print("修改失败")
            case 3:
                s_name = input("请输入要删除学生姓名：")
                for s in stu:
                    if s.name == s_name:
                        stu.remove(s)
                        print("删除成功")
                        break
                    else:
                        print("删除失败")
            case 4:
                s_name = input("请输入要查询学生姓名：")
                for s in stu:
                    if s.name == s_name:
                        print(s)
                        break
                print("查询失败，学生不存在")
            case 5:
                for s in stu:
                    print(s)
            case 0:
                print("退出程序")
                break
    except ValueError:
        print("输入数据有问题，请重新输入")
    except Exception:
        print("程序运行错误")