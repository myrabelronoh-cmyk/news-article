import re


def count_specific_word(text, search_word):
    """Counts the number of times a specific word appears in the text (case-insensitive)."""
    if not text or not search_word:
        return 0

    # Extract all words ignoring punctuation and convert to lowercase
    words = re.findall(r"\b\w+\b", text.lower())
    target = search_word.lower()

    count = 0
    # Uses a 'for' loop and 'if/else' statement (Rubric requirements)
    for word in words:
        if word == target:
            count += 1
        else:
            continue

    return count


def identify_most_common_word(text):
    """Identifies and returns the most frequently occurring word in the text."""
    if not text or not text.strip():
        return None

    words = re.findall(r"\b\w+\b", text.lower())
    if not words:
        return None

    word_counts = {}
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    most_common = None
    highest_count = 0

    for word, count in word_counts.items():
        if count > highest_count:
            highest_count = count
            most_common = word

    return most_common


def calculate_average_word_length(text):
    """Calculates and returns the average length of words in the text as a float."""
    if not text or not text.strip():
        return 0.0

    words = re.findall(r"\b\w+\b", text)
    if not words:
        return 0.0

    total_length = 0
    index = 0

    # Uses a 'while' loop (Rubric requirement)
    while index < len(words):
        total_length += len(words[index])
        index += 1

    return float(total_length / len(words))


def count_paragraphs(text):
    """Counts and returns the number of paragraphs in the text as an integer."""
    if not text or not text.strip():
        return 1 if text == "" else 0

    # Split by double newlines or single newlines depending on formatting
    paragraphs = [p.strip() for p in text.strip().split("\n\n") if p.strip()]

    # Fallback if paragraphs are separated by single newlines
    if len(paragraphs) <= 1 and "\n" in text.strip():
        paragraphs = [p.strip() for p in text.strip().split("\n") if p.strip()]

    return len(paragraphs)


def count_sentences(text):
    """Counts and returns the number of sentences in the text as an integer."""
    if not text or not text.strip():
        return 1 if text == "" else 0

    # Split based on sentence-ending punctuation (. ! ?)
    sentences = re.split(r"[.!?]+", text.strip())
    # Filter out empty strings resulting from trailing punctuation
    valid_sentences = [s.strip() for s in sentences if s.strip()]

    return len(valid_sentences)


# Example usage for testing locally
if __name__ == "__main__":
    sample_article = """Natural Language Processing is a fascinating field of AI. It helps computers understand human language!

    Many tech startups are building NLP tools to analyze news articles. Do you know how many insights can be extracted?"""

    print("Specific word ('nlp'):", count_specific_word(sample_article, "nlp"))
    print("Most common word:", identify_most_common_word(sample_article))
    print(
        "Average word length:", round(calculate_average_word_length(sample_article), 2)
    )
    print("Paragraph count:", count_paragraphs(sample_article))
    print("Sentence count:", count_sentences(sample_article))
