"""Role play scenarios for real-life English practice."""

import json
from pathlib import Path


DATA_PATH = Path(__file__).parent.parent / "data" / "scenarios.json"


def load_scenarios() -> dict:
    with open(DATA_PATH) as f:
        return json.load(f)["scenarios"]


def list_scenarios() -> None:
    scenarios = load_scenarios()
    print(f"\n{'='*60}")
    print("  ROLE PLAY SCENARIOS")
    print("  Practice real situations with native-style dialogues")
    print(f"{'='*60}")
    for key, scenario in scenarios.items():
        print(f"\n  [{key}]")
        print(f"  {scenario['title']}")
        print(f"  Setting: {scenario['setting']}")
    print()


def display_scenario(scenario_key: str) -> None:
    scenarios = load_scenarios()

    if scenario_key not in scenarios:
        available = ", ".join(scenarios.keys())
        print(f"Scenario '{scenario_key}' not found.")
        print(f"Available scenarios: {available}")
        return

    s = scenarios[scenario_key]
    print(f"\n{'='*60}")
    print(f"  ROLE PLAY: {s['title'].upper()}")
    print(f"{'='*60}")
    print(f"\nSETTING: {s['setting']}")

    print(f"\nKEY PHRASES TO USE:")
    for phrase in s["key_phrases"]:
        print(f"  • {phrase}")

    print(f"\nVOCABULARY:")
    for word in s["vocabulary"]:
        print(f"  • {word}")

    print(f"\n--- DIALOGUE ---")
    for speaker, line in s["dialogue"].items():
        label = "YOU:" if speaker == "you" else f"{speaker.upper()}:"
        print(f"\n{label}")
        print(f"  \"{line}\"")

    print(f"\n--- SLANG & EXPRESSIONS ---")
    for term, explanation in s["slang"].items():
        print(f"  '{term}': {explanation}")

    print(f"\n--- PRO TIPS ---")
    for i, tip in enumerate(s["tips"], 1):
        print(f"  {i}. {tip}")
    print()


def interactive_roleplay(scenario_key: str) -> None:
    scenarios = load_scenarios()

    if scenario_key not in scenarios:
        print(f"Scenario '{scenario_key}' not found.")
        return

    s = scenarios[scenario_key]
    print(f"\n{'='*60}")
    print(f"  INTERACTIVE ROLE PLAY: {s['title'].upper()}")
    print(f"{'='*60}")
    print(f"\nSetting: {s['setting']}")
    print("\nReady? I'll play the other person. You respond naturally.")
    print("(Type your response and press Enter. Type 'skip' to see the suggested response.)\n")

    dialogue = s["dialogue"]
    entries = list(dialogue.items())

    for speaker, line in entries:
        if speaker != "you":
            print(f"\n{speaker.upper()}: \"{line}\"")
            user_input = input("\nYOU: ").strip()

            if user_input.lower() == "skip":
                suggested = next((l for sp, l in entries if sp == "you"), "")
                print(f"Suggested: \"{suggested}\"")
                print("Try to say it out loud naturally!")
        else:
            continue

    print(f"\nGreat practice! Key slang from this scenario:")
    for term, explanation in s["slang"].items():
        print(f"  '{term}': {explanation}")

    print(f"\nPro tips:")
    for tip in s["tips"]:
        print(f"  • {tip}")
    print()
