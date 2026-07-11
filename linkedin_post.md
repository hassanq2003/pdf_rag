# 🚀 Just built a Custom PDF RAG Chatbot! 🤖📄

I'm excited to share a recent project I've been working on: a fully functional **Retrieval-Augmented Generation (RAG)** chatbot built from scratch to chat with PDF documents!

Have you ever had a massive document and just wanted to ask it questions directly? That's exactly the problem this solves.

### 🛠️ Here's how it works under the hood:

1. **Document Processing (`pypdf`)**: When a user uploads a PDF, the app parses and extracts all the text content using `pypdf`.
2. **Chunking**: The extracted text is then split into smaller, manageable chunks (defaulting to 500 characters) so that the AI can process them effectively.
3. **Embeddings (`SentenceTransformers`)**: Each chunk is passed through the `all-MiniLM-L6-v2` embedding model to convert the text into vector representations.
4. **Vector Database (`ChromaDB`)**: These vectors are stored persistently in ChromaDB. This allows for lightning-fast semantic search when a user asks a question.
5. **Retrieval & Generation (`OpenRouter` / `GPT-4o`)**: When you ask a question, the app searches ChromaDB for the most relevant document chunks. It then sends those chunks alongside your question to the LLM via OpenRouter (using `gpt-4o`) to generate an accurate answer based **strictly** on the provided context.
6. **Smart Caching (`Django ORM`)**: To save on API costs and reduce latency, I implemented a custom `QueryCache` system. If an answer can't be found in the document, it falls back to the cache, and successful queries are saved for next time!

### 💻 Tech Stack:
- **Backend:** Python, Django
- **AI/ML:** SentenceTransformers, ChromaDB
- **LLM Integration:** OpenRouter API (GPT-4o)

Building a custom RAG pipeline from scratch (handling the chunking, embeddings, and vector storage manually) was an incredible learning experience compared to just using a high-level wrapper.

Let me know what you think or if you have any questions about RAG architectures! 👇

#Python #Django #MachineLearning #AI #RAG #ChromaDB #OpenRouter #LLM #SoftwareEngineering
