import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


FILE = (
    BASE_DIR
    / "processed"
    / "embeddings"
    / "general_menu_embeddings.json"
)


with open(FILE, "r", encoding="utf-8") as f:
    data = json.load(f)


print("Total embeddings:", len(data))

print("\nFirst embedding:")
print(data[0])

print("\nKeys:")
print(data[0].keys())