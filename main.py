#!/usr/bin/env python3
"""
English Language Coach — Your personal AI tutor.
Practice like a native from New York.
"""

import sys
from language_coach.immersion_plan import display_day_plan, display_full_plan
from language_coach.vocabulary import display_theme, display_all_themes, quiz_vocabulary
from language_coach.phrases import display_all_phrases, display_phrase_by_id, phrase_drill
from language_coach.roleplay import list_scenarios, display_scenario, interactive_roleplay
from language_coach.grammar import display_grammar_lesson, display_pronunciation_guide, check_sentence
from language_coach.coach import start_conversation_session


MENU = """
╔══════════════════════════════════════════════════════════╗
║         ENGLISH LANGUAGE COACH — Learn Like a Local     ║
║              Your personal tutor from New York           ║
╚══════════════════════════════════════════════════════════╝

  [1] 7-Day Immersion Plan  — Full plan or specific day
  [2] Vocabulary Themes     — Work, Social, Travel (15 words)
  [3] Vocabulary Quiz       — Test your memory!
  [4] Essential Phrases     — 20 phrases for daily life
  [5] Phrase Drill          — Practice saying them out loud
  [6] Role Play Scenarios   — Restaurant, Interview, NYC & more
  [7] Grammar Lessons       — Fix the mistakes everyone makes
  [8] Pronunciation Guide   — Sound like a native speaker
  [9] Check My Sentence     — Get grammar feedback
  [10] Chat with Coach Alex — AI conversation practice (needs API key)
  [0] Quit

"""


def show_menu() -> None:
    print(MENU)


def handle_immersion_plan() -> None:
    print("\n[1] Show full 7-day plan overview")
    print("[2-8] Show specific day (enter the day number)")
    choice = input("\nYour choice: ").strip()

    if choice == "1":
        display_full_plan()
    elif choice.isdigit() and 1 <= int(choice) <= 7:
        display_day_plan(int(choice))
    else:
        print("Enter '1' for the full plan or a number 1-7 for a specific day.")


def handle_vocabulary() -> None:
    print("\nAvailable themes: work, social, travel")
    choice = input("Enter theme name (or 'all' to see everything): ").strip().lower()

    if choice == "all":
        display_all_themes()
    else:
        display_theme(choice)


def handle_phrases() -> None:
    print("\n[1] Show all 20 phrases")
    print("[2] Show phrases by level (beginner/intermediate)")
    print("[3] Look up a specific phrase by number (1-20)")
    choice = input("\nYour choice: ").strip()

    if choice == "1":
        display_all_phrases()
    elif choice == "2":
        level = input("Enter level (beginner/intermediate): ").strip()
        from language_coach.phrases import display_phrases_by_level
        display_phrases_by_level(level)
    elif choice == "3":
        num = input("Enter phrase number (1-20): ").strip()
        if num.isdigit():
            display_phrase_by_id(int(num))
    else:
        display_all_phrases()


def handle_roleplay() -> None:
    list_scenarios()
    print("Options: ordering_food | job_interview | asking_directions | work_meeting")
    scenario = input("\nEnter scenario key (or 'read' to read the dialogue first): ").strip()

    if not scenario or scenario == "list":
        list_scenarios()
        return

    mode = input("Mode — [r]ead dialogue or [p]ractice interactively? ").strip().lower()
    if mode == "p":
        interactive_roleplay(scenario)
    else:
        display_scenario(scenario)


def handle_grammar() -> None:
    print("\n[1] All grammar lessons")
    print("[2] Specific lesson by number (1-7)")
    print("[3] Pronunciation guide")
    choice = input("\nYour choice: ").strip()

    if choice == "1":
        display_grammar_lesson()
    elif choice == "2":
        num = input("Lesson number (1-7): ").strip()
        if num.isdigit():
            display_grammar_lesson(int(num))
    elif choice == "3":
        display_pronunciation_guide()


def handle_sentence_check() -> None:
    sentence = input("\nType your sentence and I'll check it: ").strip()
    if sentence:
        check_sentence(sentence)


def handle_coach_chat() -> None:
    print("\nConversation modes:")
    print("  [1] General practice")
    print("  [2] Vocabulary building")
    print("  [3] Grammar focus")
    print("  [4] Role play")
    print("  [5] Casual conversation")
    choice = input("\nChoose mode: ").strip()

    modes = {"1": "general", "2": "vocabulary", "3": "grammar", "4": "roleplay", "5": "conversation"}
    mode = modes.get(choice, "general")
    start_conversation_session(mode)


def main() -> None:
    print("\nWelcome to your English Language Coach!")
    print("Built for learners who want to speak like a native — starting today.\n")

    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        if command == "plan":
            day = int(sys.argv[2]) if len(sys.argv) > 2 else None
            if day:
                display_day_plan(day)
            else:
                display_full_plan()
        elif command == "vocab":
            theme = sys.argv[2] if len(sys.argv) > 2 else "all"
            if theme == "all":
                display_all_themes()
            else:
                display_theme(theme)
        elif command == "phrases":
            display_all_phrases()
        elif command == "quiz":
            quiz_vocabulary()
        elif command == "roleplay":
            scenario = sys.argv[2] if len(sys.argv) > 2 else None
            if scenario:
                display_scenario(scenario)
            else:
                list_scenarios()
        elif command == "grammar":
            display_grammar_lesson()
        elif command == "pronunciation":
            display_pronunciation_guide()
        elif command == "chat":
            start_conversation_session()
        else:
            print(f"Unknown command: {command}")
            print("Usage: python main.py [plan|vocab|phrases|quiz|roleplay|grammar|pronunciation|chat]")
        return

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        actions = {
            "1": handle_immersion_plan,
            "2": handle_vocabulary,
            "3": quiz_vocabulary,
            "4": handle_phrases,
            "5": phrase_drill,
            "6": handle_roleplay,
            "7": handle_grammar,
            "8": display_pronunciation_guide,
            "9": handle_sentence_check,
            "10": handle_coach_chat,
            "0": None,
        }

        if choice == "0":
            print("\nHasta la vista! Keep practicing — consistency is everything. You've got this!\n")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
