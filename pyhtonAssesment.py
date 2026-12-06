from collections import Counter
import re
from typing import Optional


def _extract_words(text: str) -> list[str]:
    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())


def count_specific_word(text: str, target_word: str) -> int:
    if not text or not target_word:
        print(f"Count of '{target_word}': 0")
        return 0

    clean_target = re.sub(r"[^a-zA-Z0-9]", "", target_word).lower()
    if not clean_target:
        print(f"Count of '{target_word}': 0")
        return 0

    words = _extract_words(text)
    word_count = words.count(clean_target)

    print(f"Count of '{target_word}': {word_count}")
    return word_count


def identify_most_common_word(text: str) -> Optional[str]:
    if not text or not text.strip():
        print("Most common word: None")
        return None

    words = _extract_words(text)
    if not words:
        print("Most common word: None")
        return None

    most_common_word = Counter(words).most_common(1)[0][0]
    print(f"Most common word: '{most_common_word}'")
    return most_common_word


def calculate_average_word_length(text: str) -> float:
    if not text or not text.strip():
        print("Average word length: 0")
        return 0.0

    words = _extract_words(text)
    if not words:
        print("Average word length: 0")
        return 0.0

    total_characters = sum(len(word) for word in words)
    average_length = total_characters / len(words)

    print(f"Average word length: {average_length:.2f}")
    return average_length


def count_paragraphs(text: str) -> int:
    if not text or not text.strip():
        print("Paragraph count: 0")
        return 0

    paragraphs = [block for block in re.split(r"\n\s*\n", text.strip()) if block.strip()]
    paragraph_count = len(paragraphs)

    print(f"Paragraph count: {paragraph_count}")
    return paragraph_count


def count_sentences(text: str) -> int:
    if not text or not text.strip():
        print("Sentence count: 0")
        return 0

    sentences = [segment for segment in re.split(r"[.!?]+", text.strip()) if segment.strip()]
    sentence_count = len(sentences)

    print(f"Sentence count: {sentence_count}")
    return sentence_count


def get_multiline_input() -> str:
    print("\nEnter or paste your text below.")
    print("Type 'END' on a new line and press Enter when finished:\n")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines)


def main() -> None:
    print("=" * 50)
    print("           TEXT ANALYSIS TOOL")
    print("=" * 50)

    sample_text = get_multiline_input()

    while True:
        print("\nChoose an analysis option:")
        print("1. Count occurrences of a specific word")
        print("2. Identify the most common word")
        print("3. Calculate average word length")
        print("4. Count number of paragraphs")
        print("5. Count number of sentences")
        print("6. Run full text analysis report")
        print("7. Enter new text")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()
        print("-" * 50)

        if choice == "1":
            search_word = input("Enter the word to search for: ").strip()
            count_specific_word(sample_text, search_word)
        elif choice == "2":
            identify_most_common_word(sample_text)
        elif choice == "3":
            calculate_average_word_length(sample_text)
        elif choice == "4":
            count_paragraphs(sample_text)
        elif choice == "5":
            count_sentences(sample_text)
        elif choice == "6":
            search_word = input("Enter a specific word to count in the report: ").strip()
            print("\n--- Full Analysis Results ---")
            count_specific_word(sample_text, search_word)
            identify_most_common_word(sample_text)
            calculate_average_word_length(sample_text)
            count_paragraphs(sample_text)
            count_sentences(sample_text)
        elif choice == "7":
            sample_text = get_multiline_input()
        elif choice == "8":
            print("Exiting Text Analysis Tool. Goodbye!")
            break
        else:
            print("Invalid selection. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()
