from sentence_transformers import SentenceTransformer
from groq import Groq
from vector_store import VectorStore
from config import *

class RAGPipeline:
    def __init__(self):
        self.embed_model = SentenceTransformer(EMBED_MODEL)
        self.client = Groq(api_key=GROQ_API_KEY)
        self.vector_store = None

    def build_index(self, chunks):
        embeddings = self.embed_model.encode(chunks)
        dim = embeddings.shape[1]

        self.vector_store = VectorStore(dim)
        self.vector_store.add(embeddings, chunks)

    def query(self, question):
        query_embedding = self.embed_model.encode([question])
        retrieved_chunks = self.vector_store.search(query_embedding, TOP_K)

        context = "\n".join(retrieved_chunks)
        prompt = f"""
            You are a helpful AI assistant.
            Answer ONLY using the context provided.
            If the answer is not in the context, say "I don't know".

            Context:
            {context}

            Question:
            {question}

            Answer:
            """

        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content, retrieved_chunks
    