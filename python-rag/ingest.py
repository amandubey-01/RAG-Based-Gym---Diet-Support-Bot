import os
from dotenv import load_dotenv

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

load_dotenv()

# Read data
with open("data.txt", "r", encoding="utf-8") as f:
    text = f.read()

print("Loaded data.txt")

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = splitter.split_text(text)
print(f"Total chunks created: {len(chunks)}")

# Create embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# Create FAISS vector store
vector_store = FAISS.from_texts(chunks, embeddings)

# Save FAISS locally
vector_store.save_local("faiss_index")

print("FAISS index created and saved successfully ✅")
