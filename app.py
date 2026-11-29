import streamlit as st
import random
import time

st.set_page_config(page_title="ChatBot")

st.title("Chat")

def get_reply(messege):
    messege = messege.lower()

    if "hi" in messege or "hello" in messege:
        return ("text", "hello!")
    elif "i am hungry." in messege:
        return ("text", f "I reccommend you {get_random_food()}.")
    elif messege.startswith("memo:"):
        memo = messege[3:].strip()
        return ("text", save_memo(memo))
    elif "show memo" in messege:
        return ("text", get_memo())
    elif "delete memo" in messege:
        return ("text", delete_all_memo())
    elif "cat picture" in messege:
        return ("image", get_cat_image_url())
    else:
        return ("text", "I don't understand what you are saying.")
    
def get_random_food():
    foods = ["Hamburger", "Hotdog", "Ramen", "Bibimbap", "Chicken", "Pizza", "Sushi", "Fried Rice", "Bulgogi", "Pasta", "Kimchi-jjigae"]   
    return random.choice(foods)

def save_memo(message):
    st.session_state.memo.append(message)
    return f"I will save your memo: {message}"

def get_memo():
    if len(st.session_state.memo) == 0:
        return "There is no saved memo."
    else:
        return "Saved memo:" + ",".join(st.session_state.memo) 
    
def delete_all_memo():
    st.session_state.memo = []
    return "I deleted all the memo."

def get_cat_image_url():
    return f"https://cataas.com/cat?time={time.time()}"  

#Session storage
if "chat_log" not in st.session_state:
    st.session_state.chat_log = []

if "memo" not in st.session_state:
    st.session_state.memo = []

for msg in st.session_state.chat_log:
    with st.chat_message(msg["role"]):
        if msg.get("image"):
            st.image(msg["image"])
        else:
            st.write(msg["content"])

#chat_input
user_msg = st.chat_input("Enter message.")   

if user_msg:
    with st.chat_message("user"):
        st.write(user_msg)
    st.session_state.chat_log.append({"role":"user","type":"text","content": user_msg})

    #bot reply
    reply_type, reply_msg = get_reply(user_msg)

    if reply_type == "image":
        with st.chat_message("assistant"):
            st.image(reply_msg)
        st.session_state.chat_log.append({"role":"assistant", "type": "image", "image": reply_msg})
    else:
        with st.chat_message("assistant"):
            st.write(reply_msg)
        st.session_state.chat_log.append({"role": "assistant", "type": "text", "content": reply_msg})            


