from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

load_dotenv()

app = FastAPI()

# Load vector DB once at startup
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector_store = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


class Question(BaseModel):
    question: str


def run_rag(question: str):
    docs = vector_store.similarity_search(question, k=4)
    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are a helpful fitness and diet assistant.
Answer ONLY from the context below.

Context:
{context}

Question: {question}
"""

    response = llm.invoke(prompt)
    return response.content


@app.post("/answer")
def answer(q: Question):
    answer = run_rag(q.question)
    return {"answer": answer}
