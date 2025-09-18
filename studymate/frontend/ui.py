# frontend/ui.py

import streamlit as st

def render_ui(process_pdf_callback, ask_question_callback):
    st.set_page_config(page_title="StudyMate - Local PDF Q&A", layout="wide")
    st.title("📘 StudyMate: AI-Powered PDF Q&A (Ollama Local)")

    uploaded_file = st.file_uploader("Upload your study PDF", type="pdf")

    if uploaded_file:
        index, embeddings, chunks = process_pdf_callback(uploaded_file)
        st.success("✅ PDF processed and indexed successfully")

        question = st.text_input("💡 Ask a question about your PDF:")
        if question:
            answer, retrieved = ask_question_callback(question, index, chunks, embeddings)

            st.subheader("📝 Answer")
            st.write(answer)

            st.subheader("📖 Source Context")
            for c in retrieved:
                st.info(c)
