import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE = BASE_DIR / "knowledge_base"
OUTPUT_FOLDER = BASE_DIR / "processed" / "cleaned"


REQUIRED_FIELDS = [
        "id",
        "category",
        "subcategory",
        "title",
        "keywords",
        "search_priority",
        "content"
    ]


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
def clean_text(text):
    """
    Clean a text string while preserving its meaning.

    Args:
        text (str): Input text.

    Returns:
        str: Cleaned text.
    """

    # Remove leading and trailing whitespace
    text = text.strip()

    # Replace multiple spaces, tabs and newlines
    # with a single space
    text = re.sub(r"\s+", " ", text)

    return text

# if __name__ == "__main__":

#     sample = "   Welcome     to\n\nour\trestaurant!   "

#     cleaned = clean_text(sample)

#     print(f"Original : {sample}")
#     print(f"Cleaned  : {cleaned}")
def clean_document(document):
    """
    Clean a single knowledge base document.

    Args:
        document (dict): A single knowledge base document.

    Returns:
        dict: Cleaned document.
    """

    cleaned_document = {}

    # Copy and clean string fields
    cleaned_document["id"] = document["id"].strip()
    cleaned_document["category"] = document["category"].strip()
    cleaned_document["subcategory"] = document["subcategory"].strip()

    cleaned_document["title"] = clean_text(document["title"])
    cleaned_document["content"] = clean_text(document["content"])

    # Clean each keyword individually
    cleaned_document["keywords"] = [
        clean_text(keyword)
        for keyword in document["keywords"]
    ]

    # Integer field (leave unchanged)
    cleaned_document["search_priority"] = document["search_priority"]

    return cleaned_document

# Testing of function clean document
# sample_document = {
#     "id": " GEN_001 ",
#     "category": " General ",
#     "subcategory": " Restaurant ",
#     "title": " Restaurant    Overview ",
#     "keywords": [
#         " restaurant ",
#         " overview ",
#         " about "
#     ],
#     "search_priority": 1,
#     "content": " Welcome   to\nour\trestaurant. "
# }

# cleaned = clean_document(sample_document)

# print(cleaned)

def clean_dataset(data):

    cleaned_data = []

    skipped_documents = 0

    for document in data:

        if not all(field in document for field in REQUIRED_FIELDS):

            skipped_documents += 1

            print("Skipped document: Missing required fields")

            continue

        cleaned_document = clean_document(document)

        cleaned_data.append(cleaned_document)

    return cleaned_data



def main():

    # Input file
    input_file = KNOWLEDGE_BASE / "general_menu_kb.json"

    # Output file
    output_file = OUTPUT_FOLDER / "general_menu_cleaned.json"

    # Create output directory if it doesn't exist
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    # Load dataset
    data = load_json(input_file)

    print(f"Loaded {len(data)} documents")

    # Clean dataset
    cleaned_data = clean_dataset(data)

    # Save cleaned dataset
    save_json(output_file, cleaned_data)

    print("-" * 50)
    print("Cleaning completed successfully.")
    print(f"Output File : {output_file.name}")
    print(f"Documents   : {len(cleaned_data)}")
    print("-" * 50)


if __name__ == "__main__":
    main()    