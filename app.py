import streamlit as st
from transformers import pipeline

# Page setup
st.set_page_config(page_title="AI Text Summarizer", page_icon="🧠")

st.title("🧠 AI Text Summarizer")
st.write("Paste any text below and get a short summary powered by Transformers.")

# Load summarization model (cached)
@st.cache_resource
def load_model():
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    return summarizer

summarizer = load_model()

# Input text
text = st.text_area("✍️ Enter text to summarize:", height=200)

if st.button("Summarize"):
    if len(text.strip()) < 50:
        st.warning("Please enter at least 50 characters to summarize properly.")
    else:
        with st.spinner("Generating summary..."):
            summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
            st.subheader("📋 Summary:")
            st.success(summary[0]['summary_text'])
