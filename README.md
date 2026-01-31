# RAG-Based Gym & Diet Support Bot

This project implements a Retrieval Augmented Generation (RAG) based Q&A support bot that answers user questions only from the content of a crawled website.

The system crawls fitness and diet articles, processes the text, generates embeddings, stores them in a vector database, and exposes an API endpoint to answer questions grounded strictly in the crawled content.

## Project Objective

As per the guided project brief, this system demonstrates the complete RAG workflow:

- Crawl a website

- Clean and chunk the text

- Generate embeddings

- Store embeddings in a vector database

- Retrieve relevant context for a query

- Generate answers using an LLM

- Expose the functionality through an API endpoint

- Test using Postman / curl

## Website Crawled
The following fitness & diet articles were used as the knowledge base:

- How to Build Your Own Workout Routine

- Healthy Eating Guide

- Best At-Home Workout Routines

- Beginner Bodyweight Workout

- Beginner Kettlebell Workout

These pages provide rich textual content for demonstrating a practical Q&A support bot.

## Architecture Overview
User (curl/Postman)
        ↓
Express API (Node.js)
        ↓
Python RAG Service (FastAPI)
        ↓
FAISS Vector Store
        ↓
OpenAI Embeddings + LLM

**Responsibilities**
Layer	Responsibility
Python	Crawling, chunking, embeddings, vector DB, RAG logic
FastAPI	Exposes RAG as /answer endpoint
Express	Public API /ask endpoint
FAISS	Local vector database
OpenAI	Embeddings + answer generation

## Tech Stack
**GenAI / RAG Layer (Python)**

- Python

- BeautifulSoup (crawling & cleaning)

- LangChain ecosystem

- OpenAI Embeddings (text-embedding-3-small)

- FAISS vector database

- FastAPI

**API Layer (Node.js)**

- Express.js

- Axios

## Project Structure
```
rag-support-bot/
│
├── python-rag/
│   ├── crawl.py
│   ├── ingest.py
│   ├── rag.py
│   ├── api.py
│   ├── data.txt
│   └── faiss_index/
│
├── express-api/
│   └── server.js
│
└── README.md
```

## How to Run the Project

**1. Set up Python RAG service**
`cd python-rag
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
`
Add .env:
`
OPENAI_API_KEY=your_key_here
`
**2. Crawl Website**
`python crawl.py
`
This generates data.txt.

**3. Generate Embeddings & FAISS Index**
`python ingest.py
`
This creates the faiss_index/.

**4. Start Python API**
`uvicorn api:app --reload
`
API runs on: http://127.0.0.1:8000

**5. Setup and Start Express API**
`cd express-api
npm install
node server.js
`
cd express-api
npm install
node server.js

**Testing with curl**
`curl -X POST http://localhost:3000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"Best workout at home without gym?"}'
`

You will receive a response generated only from the crawled content.

## Key Learning Outcomes
This project demonstrates:

- End-to-end RAG pipeline

- Handling real-world crawling challenges (403, headers)

- Working with embeddings and vector databases

- Grounded answer generation

- Microservice architecture (Python + Node)

- API testing using curl/Postman

**Notes**

- The bot answers strictly from the crawled articles.

- No external knowledge is used during answer generation.

- Designed to be lightweight and cost-efficient.


**Project submission for RAG guided assignment.**
