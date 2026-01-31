import os
import sys
from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

load_dotenv()

# Load embeddings and vector store
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vector_store = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

# LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def answer_question(question):
    # Retrieve top relevant chunks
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


if __name__ == "__main__":
    question = sys.argv[1]
    answer = answer_question(question)
    print("\nAnswer:\n")
    print(answer)
