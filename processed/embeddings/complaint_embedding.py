from pathlib import Path
import json

from sentence_transformers import SentenceTransformer

# ==========================================
# PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent.parent

INPUT_FILE = (
    BASE_DIR
    / "knowledge_base"
    / "complaint_batch1.json"
)

OUTPUT_FILE = (
    BASE_DIR
    / "processed"
    / "embeddings"
    / "complaint_embeddings.json"
)

# ==========================================
# LOAD MODEL
# ==========================================

print("Loading Embedding Model...")

model = SentenceTransformer(
    "sentence-transformers/all-mpnet-base-v2"
)

print("Embedding Model Loaded")

# ==========================================
# LOAD COMPLAINT DATA
# ==========================================

print("Loading Complaint Knowledge Base...")

with open(
    INPUT_FILE,
    "r",
    encoding="utf-8"
) as file:

    complaints = json.load(file)

print(f"Loaded {len(complaints)} complaint records")

# ==========================================
# CREATE EMBEDDINGS
# ==========================================

embedded_documents = []

for complaint in complaints:

    embedding = model.encode(
        complaint["content"]
    ).tolist()

    embedded_documents.append(
        {
            "id": complaint["id"],
            "text": complaint["content"],
            "metadata":
            {
                "category": complaint["category"],
                "subcategory": complaint["subcategory"],
                "title": complaint["title"],
                "keywords": complaint["keywords"],
                "search_priority": complaint["search_priority"]
            },
            "embedding": embedding
        }
    )

# ==========================================
# SAVE
# ==========================================

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        embedded_documents,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nComplaint embeddings created successfully.")
print(f"Total Documents : {len(embedded_documents)}")
print(f"Saved To : {OUTPUT_FILE}")