from transformers import pipeline

# Zero-shot classification pipeline
classifier = pipeline("zero-shot-classification",
                      model="facebook/bart-large-mnli")

# Define candidate categories for your tracker
candidate_labels = ["Food", "Transport", "Shopping", "Entertainment", "Other"]


def expense_category(item):
    """
    Categorizes an item into one of the predefined categories.
    """
    result = classifier(item, candidate_labels=candidate_labels)
    top_category = result['labels'][0]  # highest confidence
    return top_category
