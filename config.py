import os
from dotenv import load_dotenv

load_dotenv()

# --- LLM ---
GROQ_API_KEY = ""
LLM_MODEL = "llama-3.3-70b-versatile"
SYSTEM_MESSAGE = "Grounding Instructions: Strictly use the loaded documents to answer game rule queries. Do not use outside knowledge. If an can not be provided based on the loaded documents, respond with the fall back message. If an answer can be provided based on the loaded document, cite the document where the answer is found at the bottom of the query in the format Found in the <game_name> Rule Book. if answer cannot be found in context, answer that it cannot be answered based on loaded rule books. "



# --- Embeddings ---
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# --- Vector store ---
CHROMA_COLLECTION = "rulesbot"
CHROMA_PATH = "./chroma_db"

# --- Retrieval ---
N_RESULTS = 6
RELATION_THRESHOLD = 0.7


# --- Documents ---
DOCS_PATH = "./docs"
