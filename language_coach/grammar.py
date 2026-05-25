"""Grammar and pronunciation guidance with gentle corrections."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class GrammarRule:
    name: str
    explanation: str
    wrong: list[str]
    correct: list[str]
    tip: str


COMMON_MISTAKES: list[GrammarRule] = [
    GrammarRule(
        name="Present Perfect vs. Simple Past",
        explanation="Use Present Perfect (have + verb) for experiences or recent events connected to now. Use Simple Past for specific finished times.",
        wrong=["I have seen that movie yesterday.", "Did you ever go to Paris?"],
        correct=["I saw that movie yesterday.", "Have you ever been to Paris?"],
        tip="If you say a specific time (yesterday, last week, in 2020), ALWAYS use Simple Past. 'Yesterday' and 'have' cannot be friends!"
    ),
    GrammarRule(
        name="Articles: A / An / The",
        explanation="'A/An' = first mention or one of many. 'The' = specific thing you both know about. No article = general concept.",
        wrong=["I ate the apple for breakfast.", "Can you pass me a salt?", "I love the music."],
        correct=["I ate an apple for breakfast.", "Can you pass me the salt?", "I love music."],
        tip="Think of it like this: 'a dog' = any dog in the world. 'the dog' = THAT specific dog we're both thinking about right now."
    ),
    GrammarRule(
        name="Prepositions: In / On / At",
        explanation="Time: IN (months, years, periods) / ON (days, dates) / AT (specific times). Place: IN (enclosed space) / ON (surface) / AT (point/location).",
        wrong=["I'll see you on the morning.", "She works at Google in Tuesdays.", "Meet me in the corner."],
        correct=["I'll see you in the morning.", "She works at Google on Tuesdays.", "Meet me at the corner."],
        tip="Memory trick: AT is tiny (a dot on a map or a clock). ON is flat (a surface, a day on a calendar). IN is big (a country, a month, a room)."
    ),
    GrammarRule(
        name="Make vs. Do",
        explanation="'Make' is for creating something or producing a result. 'Do' is for activities, tasks, or work.",
        wrong=["I need to do my homework and then make some exercise.", "Can you do me a coffee?"],
        correct=["I need to do my homework and then do some exercise.", "Can you make me a coffee?"],
        tip="MAKE a cake, MAKE a decision, MAKE a mistake (you create something). DO your homework, DO exercise, DO business (you perform an activity)."
    ),
    GrammarRule(
        name="Say vs. Tell",
        explanation="'Tell' always needs a person: tell someone. 'Say' doesn't need a person: say something.",
        wrong=["She said me the truth.", "He told that he was tired."],
        correct=["She told me the truth.", "He said he was tired. / He told me he was tired."],
        tip="TELL needs a target — you TELL someone. SAY is floating free — you just SAY words into the air. 'Tell a story' (to someone). 'Say a word' (out loud)."
    ),
    GrammarRule(
        name="Since vs. For",
        explanation="'Since' = from a specific point in time until now. 'For' = duration of time.",
        wrong=["I've lived here since three years.", "I've known her for 2019."],
        correct=["I've lived here for three years.", "I've known her since 2019."],
        tip="FOR + a period (3 years, 2 hours, a long time). SINCE + a moment (2019, Monday, I was a child). FOR counts duration; SINCE marks the starting point."
    ),
    GrammarRule(
        name="Conditional Sentences (If...would)",
        explanation="For hypothetical situations: If + simple past → would + verb. NOT 'If I would'!",
        wrong=["If I would have more time, I would travel more.", "If I will see him, I tell him."],
        correct=["If I had more time, I would travel more.", "If I see him, I'll tell him."],
        tip="The golden rule: NEVER put 'would' right after 'if'. 'If I would' is always wrong. Think: 'If I were a millionaire...' — past tense in the if clause!"
    ),
]

PRONUNCIATION_TIPS = [
    {
        "sound": "TH sound (θ)",
        "description": "The infamous English sound that most languages don't have!",
        "technique": "Put the tip of your tongue between your teeth (or just behind your upper teeth) and blow air. It should feel slightly weird.",
        "words": ["think", "three", "through", "thanks", "Thursday"],
        "common_mistake": "Many learners say 'sink' instead of 'think', or 'tree' instead of 'three'.",
        "practice": "Say slowly: 'I THINK THURSDAY IS THREE DAYS AWAY.' Feel your tongue touch your teeth each time!"
    },
    {
        "sound": "V vs. B",
        "description": "Spanish and Portuguese speakers often confuse these. 'Very' and 'berry' are different words!",
        "technique": "For V: bite your lower lip lightly and push air through. For B: press both lips together, then pop them open.",
        "words": ["vine/bine", "very/berry", "vest/best", "vote/boat"],
        "common_mistake": "Saying 'berry good' instead of 'very good' can cause confusion or laughter!",
        "practice": "Repeat: 'I voted on a VERY big BOAT wearing my BEST VEST.'"
    },
    {
        "sound": "Schwa (ə) — The Lazy Vowel",
        "description": "The most common sound in English! It's the weak, unstressed 'uh' sound. Master this and you'll sound immediately more natural.",
        "technique": "Relax your mouth completely. Say a very lazy, weak 'uh'. Don't try hard — that's the point!",
        "words": ["about (ə-BOUT)", "banana (bə-NA-nə)", "problem (PROB-ləm)", "America (ə-MER-i-kə)"],
        "common_mistake": "Pronouncing every syllable clearly. Native speakers reduce unstressed vowels to schwas all the time.",
        "practice": "Say 'America' — the first and last 'a' should sound like a weak 'uh', not a clear 'ah'."
    },
    {
        "sound": "Word Stress",
        "description": "English changes meaning based on which syllable is stressed. This is crucial for being understood!",
        "technique": "The stressed syllable is louder, longer, and slightly higher in pitch.",
        "words": ["PREsent (noun) vs. preSENT (verb)", "OBject (noun) vs. obJECT (verb)", "REcord (noun) vs. reCORD (verb)"],
        "common_mistake": "Speaking with equal stress on all syllables makes you sound robotic and is harder to understand.",
        "practice": "Say 'I want to RECORD a new RECORD' — hear how the stress shifts?"
    },
]


def display_grammar_lesson(rule_index: Optional[int] = None) -> None:
    if rule_index is not None:
        if rule_index < 1 or rule_index > len(COMMON_MISTAKES):
            print(f"Please enter a number between 1 and {len(COMMON_MISTAKES)}.")
            return
        rules = [COMMON_MISTAKES[rule_index - 1]]
    else:
        rules = COMMON_MISTAKES

    print(f"\n{'='*60}")
    print("  GRAMMAR LESSONS — The mistakes everyone makes!")
    print("  Gentle corrections with clear explanations.")
    print(f"{'='*60}")

    for i, rule in enumerate(rules, rule_index or 1):
        print(f"\n{i}. {rule.name.upper()}")
        print(f"   {rule.explanation}")
        print(f"\n   WRONG (common mistakes):")
        for wrong in rule.wrong:
            print(f"     ✗  \"{wrong}\"")
        print(f"\n   CORRECT:")
        for correct in rule.correct:
            print(f"     ✓  \"{correct}\"")
        print(f"\n   MEMORY TIP: {rule.tip}")
    print()


def display_pronunciation_guide() -> None:
    print(f"\n{'='*60}")
    print("  PRONUNCIATION GUIDE")
    print("  Master the sounds that trip everyone up")
    print(f"{'='*60}")

    for i, tip in enumerate(PRONUNCIATION_TIPS, 1):
        print(f"\n{i}. THE {tip['sound'].upper()}")
        print(f"   {tip['description']}")
        print(f"\n   HOW TO MAKE THE SOUND:")
        print(f"   {tip['technique']}")
        print(f"\n   PRACTICE WORDS: {', '.join(tip['words'])}")
        print(f"\n   COMMON MISTAKE: {tip['common_mistake']}")
        print(f"\n   PRACTICE SENTENCE: \"{tip['practice']}\"")
    print()


def check_sentence(sentence: str) -> None:
    """Lightweight pattern-based grammar feedback."""
    feedback = []
    sentence_lower = sentence.lower()

    checks = [
        ("if i would", "Avoid 'If I would' — use 'If I had' or 'If I were' instead."),
        ("yesterday", "If you used 'yesterday', make sure you used Simple Past (not Present Perfect with 'have')."),
        ("since", "After 'since', use a specific point in time (2020, Monday, last year)."),
        ("for", "After 'for', use a duration (3 years, two hours, a long time)."),
        ("make exercise", "It's 'DO exercise', not 'make exercise'."),
        ("do a mistake", "It's 'MAKE a mistake', not 'do a mistake'."),
        ("said me", "It should be 'told me' — TELL needs a person, SAY doesn't."),
    ]

    for pattern, message in checks:
        if pattern in sentence_lower:
            feedback.append(message)

    if feedback:
        print(f"\nGrammar feedback for: \"{sentence}\"")
        for i, note in enumerate(feedback, 1):
            print(f"  {i}. {note}")
    else:
        print(f"\nLooks good! No common grammar patterns detected in: \"{sentence}\"")
        print("Remember: this is a basic check. A native speaker or Claude can give deeper feedback!")
    print()
