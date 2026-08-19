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
    / "general_menu_embeddings.json"
)


# ==========================================
# LOAD MODEL (ONLY ONCE)
# ==========================================

print("Loading Embedding Model...")

embedding_model = SentenceTransformer(
    "sentence-transformers/all-mpnet-base-v2"
)

print("Embedding Model Loaded")


# ==========================================
# LOAD EMBEDDINGS (ONLY ONCE)
# ==========================================

print("Loading Embeddings...")

with open(
    EMBEDDING_FILE,
    "r",
    encoding="utf-8"
) as file:

    documents = json.load(file)

print(f"Loaded {len(documents)} documents")