import streamlit as st
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
from vector import retriever

load_dotenv()

st.set_page_config(
    page_title="🍕 Pizza Restaurant Q&A",
    page_icon="🍕",
    layout="centered"
)

st.title("🍕 Pizza Restaurant Q&A")
st.caption("Ask anything about our pizza restaurant — powered by real reviews.")

@st.cache_resource
def load_chain():
    model = OllamaLLM(model="llama3", base_url=os.getenv("OLLAMA_BASE_URL"))
    template = """
    You are an expert in answering questions about a pizza restaurant.

    Here are some relevant reviews: {reviews}

    Here are some questions to answer: {question}
    """
    prompt = ChatPromptTemplate.from_template(template)
    return prompt | model

chain = load_chain()

def format_reviews(reviews):
    if not reviews:
        return "No reviews found."
    formatted = []
    for doc in reviews:
        rating = doc.metadata.get("rating", "N/A")
        date = doc.metadata.get("date", "Unknown date")
        content = doc.page_content
        formatted.append(f"[{date}] ⭐ {rating} - {content}")
    return "\n\n".join(formatted)

# Chat history init
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("reviews"):
            with st.expander("📋 Relevant Reviews"):
                st.text(msg["reviews"])

# Chat input
if question := st.chat_input("Ask a question about the restaurant..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Finding relevant reviews..."):
            reviews = retriever.invoke(question)
            reviews_text = format_reviews(reviews)

        with st.expander("📋 Relevant Reviews"):
            st.text(reviews_text)

        with st.spinner("Thinking..."):
            result = chain.invoke({"reviews": reviews_text, "question": question})

        st.markdown(result)

    st.session_state.messages.append({
        "role": "assistant",
        "content": result,
        "reviews": reviews_text
    })