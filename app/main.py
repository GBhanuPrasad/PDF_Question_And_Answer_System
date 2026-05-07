import streamlit as st
from pdf_utils import extract_text_from_pdf,chunk_text
from rag_pipeline import RAGPipeline

st.title("📄 PDF QA System")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    text = extract_text_from_pdf("temp.pdf")
    chunks = chunk_text(text)

    st.success("PDF processed successfully!")

    if "rag" not in st.session_state:
        rag = RAGPipeline()
        rag.build_index(chunks)
        st.session_state.rag = rag

    query = st.text_input("Ask a question:")

    if query:
        answer, sources = st.session_state.rag.query(query)

        st.subheader("Answer:")
        st.write(answer)

        st.subheader("Retrieved Context:")
        for i, src in enumerate(sources):
            st.write(f"{i+1}. {src[:200]}...")
    if "history" not in st.session_state:
        st.session_state.history=[]