import streamlit as st
from components.header import show_header
from components.navbar import show_navbar
from services.book_service import BookService
from components.book_card import display_book_card
import google.generativeai as genai
genai.configure(api_key="AIzaSyCKY8YrlGffDbRDGd9KlnqGn4rKeTj5W-s")
model = genai.GenerativeModel(model_name="gemini-1.5-flash")
st.set_page_config(page_title="Hiên Chữ - Home", layout="wide", initial_sidebar_state="collapsed")

show_header()
show_navbar(active_page="home")

st.subheader("📚 Sách mới cập nhật")

all_books = BookService.get_books()
if not all_books.empty:
    books_to_show = all_books.head(15)
    
    for i in range(0, len(books_to_show), 3):
        cols = st.columns(3)
        for j in range(3):
            if i + j < len(books_to_show):
                with cols[j]:
                    display_book_card(books_to_show.iloc[i + j])
st.sidebar.markdown("---") 
st.sidebar.header("🤖 Trợ lý tìm sách AI")


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.sidebar.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.sidebar.chat_input("Bạn muốn tìm sách gì?"):
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.sidebar.chat_message("user"):
        st.markdown(prompt)

    
    with st.sidebar.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("Đang suy nghĩ...")
        
        
        full_prompt = f"Bạn là một chuyên gia tư vấn sách. Hãy trả lời câu hỏi sau một cách thân thiện: {prompt}"
        
        try:
            response = model.generate_content(full_prompt)
            full_response = response.text
            message_placeholder.markdown(full_response)
            
            st.session_state.messages.append({"role": "assistant", "content": full_response})
        except Exception as e:
            message_placeholder.markdown("Lỗi rồi! Bạn kiểm tra lại mã API key nhé.")