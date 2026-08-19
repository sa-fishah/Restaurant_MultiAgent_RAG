from pathlib import Path
import json

from sentence_transformers import SentenceTransformer

# ==========================================
# PATH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

EMBEDDING_FILE = (
    BASE_DIR
    / "processed"
    / "embeddings"
    / "complaint_embeddings.json"
)

# ==========================================
# LOAD MODEL
# ==========================================

print("Loading Complaint Embedding Model...")

embedding_model = SentenceTransformer(
    "sentence-transformers/all-mpnet-base-v2"
)

print("Complaint Embedding Model Loaded")

# ==========================================
# LOAD EMBEDDINGS
# ==========================================

print("Loading Complaint Embeddings...")

with open(
    EMBEDDING_FILE,
    "r",
    encoding="utf-8"
) as file:

    documents = json.load(file)

print(f"Loaded {len(documents)} complaint documents")