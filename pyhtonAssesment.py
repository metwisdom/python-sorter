from collections import Counter
import re


def count_specific_word(text: str, target_word: str) -> int:
    if not text or not target_word:
        print(0)
        return 0

    # Extract clean words (ignoring punctuation) and normalize to lowercase
    words = re.findall(r'\b\w+\b', text.lower())
    target_words = re.findall(r'\b\w+\b', target_word.lower())
    count = words.count(target_words[0]) if len(target_words) == 1 else 0

    print(count)
    return count


def identify_most_common_word(text: str) -> str | None:
    if not text or not text.strip():
        print(None)
        return None

    words = re.findall(r'\b\w+\b', text.lower())
    if not words:
        print(None)
        return None

    # most_common(1) returns a list of tuples like [('word', 5)]
    most_common = Counter(words).most_common(1)[0][0]

    print(most_common)
    return most_common


def calculate_average_word_length(text: str) -> float:
    if not text or not text.strip():
        print(0)
        return 0.0

    # Extract only alphanumeric characters grouped as words (excludes punctuation/special chars)
    words = re.findall(r'\b[a-zA-Z0-9]+\b', text)
    if not words:
        print(0)
        return 0.0

    average_length = sum(len(word) for word in words) / len(words)

    print(average_length)
    return average_length


def count_paragraphs(text: str) -> int:
    if not text or not text.strip():
        print(0)
        return 0

    # Split blocks separated by one or more empty/whitespace-only lines
    paragraphs = [p for p in re.split(r'\n\s*\n', text.strip()) if p.strip()]
    count = len(paragraphs)

    print(count)
    return count


def count_sentences(text: str) -> int:
    if not text or not text.strip():
        print(0)
        return 0

    # Split by sentence-ending punctuation (. ! ?), ignoring trailing empty strings
    sentences = [s for s in re.split(r'[.!?]+', text.strip()) if s.strip()]
    count = len(sentences)

    print(count)
    return count
