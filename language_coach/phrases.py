"""20 essential daily phrases for natural English conversation."""

import json
from pathlib import Path


DATA_PATH = Path(__file__).parent.parent / "data" / "phrases.json"


def load_phrases() -> list[dict]:
    with open(DATA_PATH) as f:
        return json.load(f)["essential_phrases"]


def display_all_phrases() -> None:
    phrases = load_phrases()
    print(f"\n{'='*60}")
    print("  20 ESSENTIAL PHRASES FOR DAILY CONVERSATIONS")
    print("  Speak like a New Yorker from day one!")
    print(f"{'='*60}")

    current_level = None
    for phrase_data in phrases:
        level = phrase_data["level"]
        if level != current_level:
            current_level = level
            print(f"\n--- {level.upper()} LEVEL ---")

        print(f"\n{phrase_data['id']}. \"{phrase_data['phrase']}\"")
        print(f"   Meaning: {phrase_data['meaning']}")
        print(f"   When to use: {phrase_data['usage']}")
        print(f"   Example: {phrase_data['example']}")
        print(f"   Natural response: \"{phrase_data['response']}\"")
    print()


def display_phrase_by_id(phrase_id: int) -> None:
    phrases = load_phrases()
    match = next((p for p in phrases if p["id"] == phrase_id), None)

    if not match:
        print(f"Phrase #{phrase_id} not found. Try a number between 1 and 20.")
        return

    print(f"\n{'='*60}")
    print(f"  PHRASE #{match['id']}: \"{match['phrase'].upper()}\"")
    print(f"{'='*60}")
    print(f"\nMeaning: {match['meaning']}")
    print(f"Level: {match['level'].capitalize()}")
    print(f"When to use: {match['usage']}")
    print(f"\nReal example:")
    print(f"  {match['example']}")
    print(f"\nNatural response: \"{match['response']}\"")
    print()


def display_phrases_by_level(level: str) -> None:
    phrases = load_phrases()
    filtered = [p for p in phrases if p["level"] == level.lower()]

    if not filtered:
        print(f"No phrases found for level '{level}'. Use 'beginner' or 'intermediate'.")
        return

    print(f"\n{'='*60}")
    print(f"  {level.upper()} PHRASES ({len(filtered)} total)")
    print(f"{'='*60}")

    for p in filtered:
        print(f"\n{p['id']}. \"{p['phrase']}\"")
        print(f"   {p['meaning']}")
        print(f"   Example: {p['example']}")
    print()


def phrase_drill() -> None:
    phrases = load_phrases()
    print(f"\n{'='*60}")
    print("  PHRASE DRILL — When would you use this phrase?")
    print(f"{'='*60}\n")

    import random
    selected = random.sample(phrases, min(5, len(phrases)))

    for phrase_data in selected:
        print(f"Phrase: \"{phrase_data['phrase']}\"")
        print(f"Meaning: {phrase_data['meaning']}")
        print(f"Usage tip: {phrase_data['usage']}")
        print(f"Practice saying: \"{phrase_data['example']}\"")
        input("Press Enter when you've said it out loud... ")
        print(f"Great! Natural response: \"{phrase_data['response']}\"\n")

    print("Drill complete! These phrases are now in your muscle memory.")
