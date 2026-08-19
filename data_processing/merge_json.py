import json
from pathlib import Path

# ==============================
# Project Paths
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE = BASE_DIR / "knowledge_base"


# ==============================
# Load JSON File
# ==============================

def load_json(file_path):
    """
    Load a JSON file and return its contents.

    Args:
        file_path (Path): Path to the JSON file.

    Returns:
        list: List of knowledge documents.
    """

    # Check if the file exists
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Read JSON data
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


# ==============================
# Save JSON File
# ==============================

def save_json(file_path, data):
    """
    Save a list of documents to a JSON file.

    Args:
        file_path (Path): Path of the output JSON file.
        data (list): List of knowledge documents.
    """

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def main():

    input_files = [
        "general_batch1.json",
        "menu_batch1.json",
        "menu_batch2.json",
        "menu_batch3.json"
    ]

    merged_data = []

    for file_name in input_files:

        file_path = KNOWLEDGE_BASE / file_name

        documents = load_json(file_path)

        merged_data.extend(documents)

        print(f"Loaded {len(documents)} documents from {file_name}")

    output_file = KNOWLEDGE_BASE / "general_menu_kb.json"

    save_json(output_file, merged_data)

    print("-" * 50)
    print(f"Total Documents : {len(merged_data)}")
    print(f"Saved File      : {output_file.name}")
    print("-" * 50)



if __name__ == "__main__":
 main()            