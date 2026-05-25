"""7-day language immersion plan generator."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class DayPlan:
    day: int
    theme: str
    morning: str
    afternoon: str
    evening: str
    goal: str
    vocabulary_focus: list[str]
    challenge: str


SEVEN_DAY_PLAN = [
    DayPlan(
        day=1,
        theme="Foundations — Sound Like a Local",
        morning="Listen to 15 minutes of an American podcast (Conan O'Brien Needs a Friend or How I Built This). Don't worry about understanding everything — focus on the RHYTHM of the language.",
        afternoon="Learn and practice the 5 most common greetings. Say them out loud 10 times each until they feel natural.",
        evening="Watch a 20-minute episode of a sitcom (Friends, Brooklyn Nine-Nine) with English subtitles. Notice casual speech patterns.",
        goal="By end of day you can greet someone naturally and understand 60% of casual speech.",
        vocabulary_focus=["What's up?", "How's it going?", "Nice to meet you!", "Take care!", "Catch you later!"],
        challenge="Text a friend or family member entirely in English for one hour."
    ),
    DayPlan(
        day=2,
        theme="Workplace English — Own the Meeting Room",
        morning="Study 5 work vocabulary words (pitch, deadline, collaborate, delegate, negotiate). Create one sentence with each.",
        afternoon="Practice the job interview scenario. Read it aloud, then try to do it from memory.",
        evening="Watch a business scene from a movie (The Devil Wears Prada, The Social Network) — notice how characters speak in professional settings.",
        goal="Confidently discuss work tasks, give updates, and ask professional questions.",
        vocabulary_focus=["pitch", "deadline", "collaborate", "delegate", "negotiate"],
        challenge="Record yourself doing a 60-second work update as if presenting to your boss. Listen back and notice your pronunciation."
    ),
    DayPlan(
        day=3,
        theme="Social English — Make Friends Like a New Yorker",
        morning="Learn 5 social words (vibe, hang out, small talk, ghosting, catch up). Use each in a real sentence about your life.",
        afternoon="Practice making small talk: pick 3 topics (weather, weekend plans, food) and practice starting a conversation about each.",
        evening="Read the comment section of an English YouTube video. Notice informal language, slang, abbreviations.",
        goal="Start and maintain a casual conversation in English without awkward silences.",
        vocabulary_focus=["vibe", "hang out", "small talk", "ghosting", "catch up"],
        challenge="Write a 100-word message to a friend describing your week — using only English slang you learned today."
    ),
    DayPlan(
        day=4,
        theme="Food & Everyday Life — Navigate Real Situations",
        morning="Study the restaurant scenario. Learn the 6 key phrases. Practice ordering your favorite meal in English.",
        afternoon="Learn 10 essential daily phrases from the list. Focus on natural pronunciation — say them as one fluid phrase, not word by word.",
        evening="Watch a cooking show or food documentary in English (Chef's Table on Netflix). Food vocabulary is rich and memorable.",
        goal="Order food, ask for modifications, understand a menu, and pay the bill — all in English.",
        vocabulary_focus=["I'd like to order...", "What do you recommend?", "Can I get that to go?", "Could I have the check?"],
        challenge="Order something in English at a local restaurant or coffee shop — or call a restaurant and ask about their menu."
    ),
    DayPlan(
        day=5,
        theme="Travel English — Navigate Any City",
        morning="Learn 5 travel vocabulary words (layover, jet lag, backpacking, itinerary, off the beaten path). Use memory tricks.",
        afternoon="Practice the 'asking for directions' scenario. Do it forward, backward, and then improvise your own version.",
        evening="Watch a travel vlog or documentary filmed in an English-speaking city (New York, London, Sydney). Listen to real interactions.",
        goal="Ask for help confidently, understand directions, and navigate transportation in any English-speaking city.",
        vocabulary_focus=["layover", "jet lag", "itinerary", "off the beaten path", "within walking distance"],
        challenge="Plan a fake trip to New York in English — write your itinerary using proper travel vocabulary."
    ),
    DayPlan(
        day=6,
        theme="Grammar & Pronunciation Polish — Sound Educated",
        morning="Focus on 3 common grammar mistakes: present perfect vs. simple past, articles (a/an/the), and prepositions (in/on/at).",
        afternoon="Record yourself speaking for 5 minutes about your day. Listen back and identify 3 pronunciation areas to improve.",
        evening="Practice the work meeting scenario — this time focus on grammar. Notice tense usage in professional communication.",
        goal="Speak with more grammatical confidence and better pronunciation in formal contexts.",
        vocabulary_focus=["I have been working on...", "I worked on... (last week)", "I'll get back to you on that.", "That makes sense."],
        challenge="Write a professional email using at least 5 phrases from the essential phrases list."
    ),
    DayPlan(
        day=7,
        theme="Full Immersion Day — Put It All Together",
        morning="Review all vocabulary from Days 1-6. Test yourself: cover the definitions and see how many you remember.",
        afternoon="Do all 4 practice scenarios back to back — restaurant, interview, directions, meeting. Time yourself.",
        evening="Free English immersion: watch a full movie in English (no subtitles if you can!), read an English article, write 200 words in English about your week.",
        goal="Flow naturally through any social or professional situation in English.",
        vocabulary_focus=["All vocabulary from Days 1-6"],
        challenge="Speak ONLY English for 3 hours. If you don't know a word, describe it in English instead of switching languages."
    ),
]


def display_day_plan(day: int) -> None:
    if day < 1 or day > 7:
        print("Please enter a day between 1 and 7.")
        return

    plan = SEVEN_DAY_PLAN[day - 1]
    print(f"\n{'='*60}")
    print(f"  DAY {plan.day}: {plan.theme.upper()}")
    print(f"{'='*60}")
    print(f"\nDAILY GOAL: {plan.goal}")
    print(f"\nMORNING ACTIVITY:")
    print(f"  {plan.morning}")
    print(f"\nAFTERNOON ACTIVITY:")
    print(f"  {plan.afternoon}")
    print(f"\nEVENING ACTIVITY:")
    print(f"  {plan.evening}")
    print(f"\nVOCABULARY FOCUS:")
    for word in plan.vocabulary_focus:
        print(f"  • {word}")
    print(f"\nDAILY CHALLENGE:")
    print(f"  {plan.challenge}")
    print()


def display_full_plan() -> None:
    print(f"\n{'='*60}")
    print("  YOUR 7-DAY ENGLISH IMMERSION PLAN")
    print("  Like having a personal coach from New York!")
    print(f"{'='*60}")
    for plan in SEVEN_DAY_PLAN:
        print(f"\nDay {plan.day}: {plan.theme}")
        print(f"  Goal: {plan.goal}")
    print()
