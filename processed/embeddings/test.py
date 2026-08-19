from pathlib import Path
import json


BASE_DIR = Path(__file__).resolve().parent.parent.parent

INPUT_FILE = (
    BASE_DIR
    / "processed"
    / "cleaned"
    / "general_menu_cleaned.json"
)


with open(INPUT_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)


print("Data Type:")
print(type(data))


print("\nFirst Document:")
print(data[0])


print("\nAvailable Keys:")
print(data[0].keys())