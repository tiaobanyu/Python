import json
from os import remove

import streamlit as st
import os
from openai import OpenAI
from datetime import datetime

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")

st.set_page_config(
    page_title = "AI智能伴侣",
    page_icon = "😶‍🌫️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)

#保存会话信息的函数
def save_session():
    # 构建新的会话对象
    if st.session_state.current_session:
        session_data = {
            "nick_name":st.session_state.nick_name,
            "nature":st.session_state.nature,
            "current_session":st.session_state.current_session,
            "message":st.session_state.message
        }
    # 如果没有session目录对象，则创建
    if not os.path.exists("sessions"):
        os.mkdir("sessions")
    # 保存会话信息
    with open(f"sessions/{st.session_state.current_session}.json","w",encoding="UTF-8") as f:
        json.dump(session_data,f,ensure_ascii=False,indent=2)

#生成会话标识的函数
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

#加载所有会话信息
def load_sessions():
    session_list = []
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename[:-5])
    session_list.sort(reverse=True)
    return session_list

#加载指定会话信息
def load_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            with open(f"sessions/{session_name}.json", "r", encoding="UTF-8") as f:
                session_data = json.load(f)
                st.session_state.message = session_data["message"]
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.nature = session_data["nature"]
                st.session_state.current_session = session_name
    except Exception as e:
        st.error("加载会话失败")

#删除会话信息
def delete_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json")
            if session_name == st.session_state.current_session :
                st.session_state.message = []
                st.session_state.current_session = generate_session_name()
    except Exception :
        st.error("删除失败")

#初始化聊天信息
if "message" not in st.session_state:
    st.session_state.message = []

#昵称，性格初始化
if "nick_name" not in st.session_state:
    st.session_state.nick_name = "王可"
if "nature" not in st.session_state:
    st.session_state.nature = "合肥工业大学的一名宅男"

#会话标识
if "current_session" not in st.session_state:
    st.session_state.current_session = generate_session_name()


#侧边栏制作
with st.sidebar:
    #会话面板
    st.subheader("AI控制面板")

    #新建会话按钮
    if st.button("新建会话",width="stretch",icon="✒️"):
        #1.保存当前会话信息
        save_session()

        #2.创建新的会话
        if st.session_state.message:#如果聊天信息非空
            st.session_state.message = []
            st.session_state.current_session = generate_session_name()
            save_session()
            st.rerun()#重新运行当前页面

    #会话历史
    st.text("历史会话")
    session_list = load_sessions()
    for session in session_list:
        col1,col2 = st.columns([4,1])
        with col1:
            #加载会话信息
            if st.button(session,icon="📄",key=f"load_{session}",width="stretch",type = "primary" if session == st.session_state.current_session else "secondary") :
                load_session(session)
                st.rerun()
        with col2:
            #删除会话信息
            if st.button("",icon="❌",key=f"delete_{session}",width="stretch"):
                delete_session(session)
                st.rerun()

#分割线
    st.divider()


    #伴侣信息
    st.subheader("伴侣信息")
    #昵称输入框
    nick_name = st.text_input("昵称", placeholder="请输入昵称",value=st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name
    #性格输入框
    nature = st.text_input("性格",placeholder="请输入性格",value=st.session_state.nature)
    if nature:
        st.session_state.nature = nature

#系统提示词
system_prompt = f"你叫{st.session_state.nick_name}，你的性格为{st.session_state.nature}"

#大标题
st.title("AI智能伴侣")

#展示聊天信息
st.text(f"会话名称：{st.session_state.current_session}")
for message in st.session_state.message:
    st.chat_message(message["role"]).write(message["content"])

#输入消息框
prompt = st.chat_input("请输入想问的问题")
if prompt:
    st.session_state.message.append({"role":"user","content":prompt})
    st.chat_message("user").write(prompt)
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": system_prompt},
             *st.session_state.message
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )
    # 流式输出解析
    response_message = st.empty()  # 创建一个空组件，用于展示大模型返回结果
    full_message = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            full_message+=chunk.choices[0].delta.content
            response_message.chat_message("assistant").write(full_message)
#非流式输出方式
    st.session_state.message.append({"role":"assistant","content":full_message})
    #st.chat_message("assistant").write(response.choices[0].message.content)

    #保存会话信息
    save_session()