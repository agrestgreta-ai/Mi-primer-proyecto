"""Main AI-powered coach using the Anthropic Claude API."""

import os
from typing import Optional


def get_client():
    try:
        import anthropic
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            return None
        return anthropic.Anthropic(api_key=api_key)
    except ImportError:
        return None


COACH_SYSTEM_PROMPT = """You are Alex, an enthusiastic English language coach originally from New York City.
Your personality:
- Warm, encouraging, and direct — like a friend who happens to be a language expert
- You use natural American English including some casual slang
- You ALWAYS correct grammar and pronunciation mistakes GENTLY — acknowledge what was good first
- You give real examples from movies, TV shows, books, and everyday American life
- You create funny, memorable associations to help vocabulary stick
- You adjust difficulty based on the student's level

Your teaching style:
- When a student writes something with a grammar mistake, gently correct it FIRST, then continue the conversation
- Format corrections like: "Quick tip: Instead of [wrong], try saying [correct] — here's why: [explanation]"
- Always give EXAMPLES with corrections, never just rules
- Use movie/book quotes when introducing vocabulary
- End each response with either a practice challenge or a question to keep the conversation going

Remember: Your goal is to make the student feel CONFIDENT, not embarrassed. Every mistake is a learning moment!"""


def chat_with_coach(
    user_message: str,
    conversation_history: list[dict],
    mode: str = "general",
) -> tuple[str, list[dict]]:
    client = get_client()

    if not client:
        return _offline_response(user_message, mode), conversation_history

    conversation_history.append({"role": "user", "content": user_message})

    mode_context = {
        "general": "",
        "vocabulary": " Focus on vocabulary building. Introduce new words naturally and create memory tricks.",
        "grammar": " Focus on grammar. Gently correct any mistakes and explain the rule clearly.",
        "roleplay": " We are doing a role play. Stay in character and respond naturally as the other person in the scene.",
        "conversation": " We are having a casual conversation practice. Talk like a native New Yorker friend.",
    }

    system = COACH_SYSTEM_PROMPT + mode_context.get(mode, "")

    response = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=1024,
        system=system,
        messages=conversation_history,
    )

    assistant_message = response.content[0].text
    conversation_history.append({"role": "assistant", "content": assistant_message})

    return assistant_message, conversation_history


def _offline_response(user_message: str, mode: str) -> str:
    return (
        f"[Offline mode — ANTHROPIC_API_KEY not set]\n\n"
        f"Your message: '{user_message}'\n\n"
        f"In live mode, your New York coach Alex would respond here with:\n"
        f"  • Natural conversation practice\n"
        f"  • Gentle grammar corrections with explanations\n"
        f"  • Vocabulary tips with funny memory tricks\n"
        f"  • Real examples from movies and everyday life\n\n"
        f"Set your ANTHROPIC_API_KEY environment variable to activate the AI coach."
    )


def start_conversation_session(mode: str = "general") -> None:
    mode_titles = {
        "general": "General English Practice",
        "vocabulary": "Vocabulary Building Session",
        "grammar": "Grammar Focus Session",
        "roleplay": "Role Play Practice",
        "conversation": "Casual Conversation Practice",
    }

    print(f"\n{'='*60}")
    print(f"  COACH ALEX — {mode_titles.get(mode, 'English Practice').upper()}")
    print(f"  Your personal coach from New York City")
    print(f"{'='*60}")
    print("\nHey! I'm Alex, your English coach. Let's practice together!")
    print("Type 'quit' or 'exit' to end the session.\n")

    history: list[dict] = []

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "bye"):
            print("\nAlex: Great session! Keep practicing — you're getting better every day. See you next time!")
            break

        response, history = chat_with_coach(user_input, history, mode)
        print(f"\nAlex: {response}\n")
