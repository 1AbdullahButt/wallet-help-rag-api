# Submission: Wallet Help RAG API

| What | Link |
|---|---|
| GitHub repository | https://github.com/1AbdullahButt/wallet-help-rag-api |
| Live backend (API docs) | https://wallet-help-rag-api-production.up.railway.app/docs |
| Live frontend | https://wallet-help-rag-api.vercel.app |
| LinkedIn post | (paste your post link here after posting) |
| Postman bonus | Screenshot of the collection run against the Railway URL (attach it to the form). Collection: `Mini-RAG-API.postman_collection.json` in this repo |

---

## LinkedIn post draft

I built TitliPay Help Assistant, an AI help desk for a (made-up) digital wallet that answers customer questions from the company's own help documents.

The problem: wallet support teams answer the same questions every day: "my transfer failed but the money is gone", "I was charged twice", "I lost my card". Customers want a quick, correct answer, not a long wait.

How it works: you ask a question, the backend searches the help documents for the most relevant parts using embeddings, and Gemini writes an answer using only those parts. Every answer shows which document it came from, and if the answer isn't in the documents, it says so instead of guessing.

Tech stack:
- Backend: Python, FastAPI, Pydantic
- AI: Gemini API (embeddings + LLM), NumPy for vector search
- Frontend: HTML, CSS, JavaScript
- Testing: pytest (10 tests) and Postman
- Deployment: Railway (API) and Vercel (frontend)

What I learned: [WRITE ONE HONEST SENTENCE HERE: one thing you found hard and how you solved it]

Try it: https://wallet-help-rag-api.vercel.app
Code: https://github.com/1AbdullahButt/wallet-help-rag-api

Built during the AI Engineering Bootcamp at @atomcamp.

#FastAPI #RAG #GenerativeAI #Python #AIEngineering

(Add one screenshot of the live page answering a question, ideally on your phone.)
