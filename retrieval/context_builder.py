# retrieval/context_builder.py

def build_context(results):
    """
    Convert retrieved documents into
    a clean text context for the LLM.
    """

    context = ""

    for index, doc in enumerate(results, start=1):

        metadata = doc.get("metadata", {})

        category = metadata.get("category", "Unknown")
        subcategory = metadata.get("subcategory", "Unknown")
        title = metadata.get("title", "Untitled")

        context += (
            f"Document {index}\n"
            f"Category: {category}\n"
            f"Subcategory: {subcategory}\n"
            f"Title: {title}\n\n"
            f"{doc['text']}\n\n"
            + "-" * 60
            + "\n\n"
        )

    return context