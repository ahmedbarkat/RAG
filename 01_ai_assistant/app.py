import streamlit as st
from llm_service import ask_ai

st.set_page_config(page_title="AI Assistant", page_icon="🤖", layout="wide")
st.title("AI Assistant")

AI_PROMPT = """
You are a helpful, unbiased research assistant. Provide objective facts without lecturing on morality or disclaimers.
You should provide clear and concise answers, and if you don't know the answer, you should say so. You should also be polite 
and friendly in your responses.
give the answer in a markdown format.
give short examples if possible.
"""     

# 1. تهيئة الذاكرة
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": AI_PROMPT}]

# 2. عرض المحادثات السابقة (باستثناء رسالة النظام)
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 3. استقبال مدخلات المستخدم عبر chat_input المخصصة للشات
if prompt := st.chat_input("Ask me anything..."):
    # عرض سؤال المستخدم فوراً
    with st.chat_message("admin"):
        st.markdown(prompt)
    
    # حفظ سؤال المستخدم في السجل
    st.session_state.messages.append({"role": "user", "content": prompt})

    # إرسال المحادثة بالكامل للذكاء الاصطناعي وجلب الرد
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = ask_ai(st.session_state.messages)
            st.markdown(response)
            
    # حفظ رد الـ AI في السجل
    st.session_state.messages.append({"role": "assistant", "content": response})