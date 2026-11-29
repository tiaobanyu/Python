class Qu :
    def __init__(self,q_name,q_height,q_weight,q_color):
        self.name = q_name
        self.height = q_height
        self.weight = q_weight
        self.color = q_color

    def __str__(self) -> str:
        return f"{self.name},{self.height},{self.weight},{self.color}"
    def __eq__(self,other:object) -> bool:
        return self.weight == other.weight and self.height == other.height
    def say(self):
        print(f"{self.name}大喊自己是条区，自己身高为{self.height},体重为{self.weight}，自己的颜色是{self.color}")
qu1 = Qu("王可",160,180,"彩色")
qu1.say()
qu2 = Qu("王鸡",180,160,"黑色")
print(qu1)
print(qu1 == qu2)
print(qu2.__dict__)