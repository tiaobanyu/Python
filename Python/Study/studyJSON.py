import json

#序列化
# obj = {
#     "name":"王可",
#     "age":888,
#     "gender":"girl",
#     "hobbies":["撸管","打游戏"]
# }
# with open("session.json","w",encoding = "UTF-8") as f :
#     json.dump(obj,f,ensure_ascii=False,indent=2)

#反序列化
with open("session.json","r",encoding="UTF-8") as f:
    user = json.load(f)
    print(user)