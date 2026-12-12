# PDF RAG Chatbot

This project is a Retrieval-Augmented Generation (RAG) chatbot built with Django. It allows users to upload PDF documents and ask questions about their content. The app extracts the text, stores the embeddings in ChromaDB, and uses OpenRouter (GPT-4o) to generate answers based on the uploaded document's context.

## Prerequisites

- Python 3.10+
- pip (Python package installer)

## Setup Instructions

### 1. Clone the repository
Navigate to the folder where you want to set up the project:
```bash
git clone <repository-url>
cd pdf_rag
```
*(If you have already downloaded the folder, just navigate to the `pdf_rag` directory in your terminal).*

### 2. Create a Virtual Environment (Recommended)
It is recommended to use a virtual environment to manage dependencies.
```bash
python -m venv venv
```

Activate the virtual environment:
- **Windows:**
  ```bash
  .\venv\Scripts\activate
  ```
- **macOS / Linux:**
  ```bash
  source venv/bin/activate
  ```

### 3. Install Dependencies
Install all the required Python packages from the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

### 4. Set up Environment Variables
The app uses OpenRouter to communicate with LLMs. You need to provide an API key.

1. Create a `.env` file in the root directory (the same level as `manage.py`).
2. Add your OpenRouter API key to the file like this:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here

   # Optional Django settings (needed before deploying publicly)
   DJANGO_SECRET_KEY=your_long_random_secret_key
   DJANGO_DEBUG=True
   DJANGO_ALLOWED_HOSTS=
   ```

### 5. Run Database Migrations
Since this is a Django project, and it uses a database for caching queries, you need to apply the migrations:
```bash
python manage.py migrate
```

### 6. Run the Development Server
Start the Django development server:
```bash
python manage.py runserver
```

You can now access the app by opening your web browser and navigating to:
**http://127.0.0.1:8000/**

---

## Tech Stack

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![OpenAI](https://img.shields.io/badge/chatGPT-74aa9c?style=for-the-badge&logo=openai&logoColor=white)

- **Web Framework:** Django
- **Embeddings:** SentenceTransformers (`all-MiniLM-L6-v2`)
- **Vector Database:** ChromaDB
- **LLM API:** OpenRouter (using `openai/gpt-4o`)
- **PDF Extraction:** pypdf
