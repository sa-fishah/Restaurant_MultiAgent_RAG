from pathlib import Path
import json

from sentence_transformers import SentenceTransformer


# =====================================================
# PATH CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "cleaned"
    / "general_menu_cleaned.json"
)

OUTPUT_FILE = (
    BASE_DIR
    / "embeddings"
    / "general_menu_embeddings.json"
)


# Create output directory if not exists
OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)


# =====================================================
# LOAD EMBEDDING MODEL
# =====================================================

print("=" * 60)
print("Loading Embedding Model...")
print("=" * 60)


model = SentenceTransformer(
    "sentence-transformers/all-mpnet-base-v2"
)


print("✓ Embedding Model Loaded")


# =====================================================
# LOAD CLEANED DATA
# =====================================================

print("\nLoading Cleaned JSON...")


with open(
    INPUT_FILE,
    "r",
    encoding="utf-8"
) as file:

    documents = json.load(file)


print(f"✓ Documents Loaded: {len(documents)}")


# =====================================================
# EXTRACT TEXT
# =====================================================

print("\nPreparing Text Data...")


texts = []

for doc in documents:
    texts.append(
        doc["content"]
    )


print(f"✓ Text Samples Prepared: {len(texts)}")


# =====================================================
# GENERATE EMBEDDINGS
# =====================================================

print("\nGenerating Embeddings...")


embeddings = model.encode(
    texts,
    show_progress_bar=True
)


print("✓ Embeddings Generated")


# =====================================================
# STORE EMBEDDINGS
# =====================================================

print("\nSaving Embeddings...")


embedding_documents = []


for index, doc in enumerate(documents):

    embedding_documents.append(
        {
            "id": index,

            "text": doc["content"],

            "metadata": {
    "category": doc.get("category"),
    "subcategory": doc.get("subcategory"),
    "title": doc.get("title"),
    "keywords": doc.get("keywords"),
    "search_priority": doc.get("search_priority")
},

            "embedding": embeddings[index].tolist()
        }
    )


with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        embedding_documents,
        file,
        indent=4
    )


print("=" * 60)
print("Embedding Process Completed")
print("=" * 60)

print(f"Output File: {OUTPUT_FILE}")
print(f"Total Vectors: {len(embedding_documents)}")
print(f"Vector Dimension: {len(embedding_documents[0]['embedding'])}")