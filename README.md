
# Pizza Restaurant Q&A with Streamlit

An interactive Streamlit application that allows users to ask questions about a pizza restaurant. The app uses LangChain, Ollama, and Chroma vector search to retrieve real customer reviews and generate contextual answers.

---

## Features
- Chat-style Q&A interface built with Streamlit.
- Uses LangChain OllamaLLM (`llama3`) for natural language responses.
- Retrieves relevant reviews from a Chroma vector database.
- Displays supporting reviews alongside answers for transparency.
- Embeds reviews using OllamaEmbeddings (`mxbai-embed-large`).
- Caches the chain for performance with `st.cache_resource`.

---

## Project Structure
```
.
├── app.py                        # Main Streamlit app
├── realistic_restaurant_reviews.csv  # Dataset of restaurant reviews
├── vector.py                     # Retriever logic
├── chroma_langchain_db/          # Persistent Chroma vector store
├── requirements.txt              # Dependencies
└── README.md                     # Documentation
```

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/pizza-qa.git
   cd pizza-qa
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate      # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Create a `.env` file in the project root:
   ```env
   OLLAMA_BASE_URL=http://localhost:11434
   ```

   Ensure Ollama is installed and running.

---

## Dataset
The app uses `realistic_restaurant_reviews.csv`, which should contain:
- **Title**: Short headline of the review
- **Review**: Full review text
- **Rating**: Numeric rating (e.g., 1–5)
- **Date**: Date of the review

These reviews are embedded and stored in ChromaDB for retrieval.

---

## Running the App
Start the Streamlit app:
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`.

---

## Dependencies
Listed in `requirements.txt`:
```
langchain
langchain-ollama
langchain-chroma
langchain-core
python-dotenv
pandas
streamlit
```

---

## How It Works
1. User asks a question in the chat.
2. The retriever fetches the top 5 most relevant reviews from Chroma.
3. Reviews are formatted and passed to the LLM (`llama3`).
4. The model generates an answer, citing relevant reviews.
5. Both the answer and supporting reviews are displayed in the UI.

---

## Example Questions
- "What do people say about the crust?"
- "Are customers happy with the delivery service?"
- "How is the staff friendliness rated?"
