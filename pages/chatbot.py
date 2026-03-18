import streamlit as st
import google.generativeai as genai
from components.header import show_header
from components.navbar import show_navbar


API_KEY = "AIzaSyCKY8YrlGffDbRDGd9KlnqGn4rKeTj5W-s"
genai.configure(api_key=API_KEY)


st.set_page_config(page_title="Hiên Chữ - Chatbot", layout="wide")
show_header()
show_navbar()

st.title("🤖 Trợ lý giới thiệu sách AI")


def initialize_ai():
    
    model_names = ['gemini-1.5-flash', 'gemini-1.5-pro', 'gemini-pro']
    for name in model_names:
        try:
            model = genai.GenerativeModel(name)
           
            model.generate_content("hi", generation_config={"max_output_tokens": 1})
            return model
        except:
            continue
    return None


if "model_ai" not in st.session_state:
    with st.spinner("Đang kết nối với bộ não AI..."):
        st.session_state.model_ai = initialize_ai()


if st.session_state.model_ai is None:
    st.error("❌ Không tìm thấy bộ não AI nào hoạt động.")
    st.warning("Có thể do mã API của bạn hoặc vùng địa lý. Bạn hãy thử tạo lại API Key mới tại Google AI Studio nhé!")
    st.stop()


if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Bạn đang tìm cuốn sách gì?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
           
            response = st.session_state.model_ai.generate_content(f"Bạn là chuyên gia tư vấn sách. {prompt}")
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"Lỗi khi trả lời: {e}")