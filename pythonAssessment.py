from collections import Counter
import re
from typing import Optional


def _extract_words(text: str) -> list[str]:
    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())


def count_specific_word(text: str, target_word: str) -> int:
    return text.lower().count(target_word.lower()) if target_word.strip() else 0


def identify_most_common_word(text: str) -> Optional[str]:
    words = _extract_words(text)
    return Counter(words).most_common(1)[0][0] if words else None


def calculate_average_word_length(text: str) -> float:
    words = _extract_words(text)
    total = 0
    for word in words:
        total += len(word)
    return total / len(words) if words else 0.0


def count_paragraphs(text: str) -> int:
    return sum(bool(block.strip()) for block in re.split(r"\n\s*\n", text.strip())) or 1


def count_sentences(text: str) -> int:
    return sum(bool(sentence.strip()) for sentence in re.split(r"[.!?]+", text.strip())) or 1


def get_multiline_input() -> str:
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines)


def main() -> None:
    sample_text = get_multiline_input()
    actions = {
        "2": identify_most_common_word,
        "3": calculate_average_word_length,
        "4": count_paragraphs,
        "5": count_sentences,
    }
    while True:
        choice = input("Choose 1-8: ").strip()
        if choice == "1":
            print(count_specific_word(sample_text, input("Search word: ").strip()))
        elif choice == "6":
            word = input("Search word: ").strip()
            print(count_specific_word(sample_text, word), *(action(sample_text) for action in actions.values()), sep="\n")
        elif choice == "7":
            sample_text = get_multiline_input()
        elif choice == "8":
            break
        elif choice in actions:
            print(actions[choice](sample_text))
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
