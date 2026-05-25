"""Vocabulary memory system with themed word groups and memory tricks."""

import json
import random
from pathlib import Path


DATA_PATH = Path(__file__).parent.parent / "data" / "vocabulary.json"


def load_vocabulary() -> dict:
    with open(DATA_PATH) as f:
        return json.load(f)


def display_theme(theme_name: str) -> None:
    data = load_vocabulary()
    themes = data["themes"]

    if theme_name not in themes:
        available = ", ".join(themes.keys())
        print(f"Theme '{theme_name}' not found. Available themes: {available}")
        return

    words = themes[theme_name]["words"]
    print(f"\n{'='*60}")
    print(f"  VOCABULARY THEME: {theme_name.upper()}")
    print(f"  {len(words)} words to master")
    print(f"{'='*60}")

    for i, entry in enumerate(words, 1):
        print(f"\n{i}. {entry['word'].upper()}")
        print(f"   Definition: {entry['definition']}")
        print(f"   Example: \"{entry['example']}\"")
        print(f"   From movies/books: {entry['movie_reference']}")
        print(f"   Memory trick: {entry['memory_trick']}")
    print()


def display_all_themes() -> None:
    data = load_vocabulary()
    themes = data["themes"]
    print(f"\n{'='*60}")
    print("  VOCABULARY THEMES")
    print(f"{'='*60}")
    total = 0
    for theme, content in themes.items():
        count = len(content["words"])
        total += count
        print(f"\n  {theme.upper()} ({count} words)")
        for word_data in content["words"]:
            print(f"    • {word_data['word']}: {word_data['definition']}")
    print(f"\nTotal vocabulary: {total} words across {len(themes)} themes")
    print()


def quiz_vocabulary() -> None:
    data = load_vocabulary()
    all_words = []
    for theme_content in data["themes"].values():
        all_words.extend(theme_content["words"])

    random.shuffle(all_words)
    score = 0
    questions = min(5, len(all_words))

    print(f"\n{'='*60}")
    print("  VOCABULARY QUIZ — Test your memory!")
    print(f"  {questions} questions. Read the definition and type the word.")
    print(f"{'='*60}\n")

    for i, entry in enumerate(all_words[:questions], 1):
        print(f"Question {i}/{questions}")
        print(f"Definition: {entry['definition']}")
        print(f"Hint: {entry['memory_trick']}")
        answer = input("Your answer: ").strip().lower()
        correct = entry["word"].lower()

        if answer == correct:
            print(f"Correct! Great job!\n")
            score += 1
        else:
            print(f"Not quite. The answer is: {entry['word'].upper()}")
            print(f"Example: \"{entry['example']}\"\n")

    print(f"Quiz complete! Your score: {score}/{questions}")
    if score == questions:
        print("Perfect score! You're ready for a real conversation!")
    elif score >= questions * 0.7:
        print("Great work! Keep practicing and you'll nail it.")
    else:
        print("Keep going! Review the memory tricks and try again.")
    print()
