from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="vectordb")

collection = client.get_or_create_collection("pdfs")

def extract_text(pdf_path):
    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text

def chunk_text(text, chunk_size=500):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


def store_chunks(chunks):
    global client

    # Delete old collection if it exists
    try:
        client.delete_collection("pdfs")
    except:
        pass

    # Create a fresh collection
    collection = client.create_collection("pdfs")

    for i, chunk in enumerate(chunks):
        embedding = embedding_model.encode(chunk).tolist()

        collection.add(
            ids=[str(i)],
            documents=[chunk],
            embeddings=[embedding],
        )

def retrieve(question):
    collection = client.get_collection("pdfs")

    embedding = embedding_model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3,
    )

    return results["documents"][0]