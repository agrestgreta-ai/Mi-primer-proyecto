# English Language Coach

A personal English language tutor that teaches you to speak like a native — with the energy of a coach straight from New York City.

## Features

- **7-Day Immersion Plan** — Structured daily activities from beginner to fluent
- **Vocabulary Memory System** — 15 words grouped by theme (Work, Social, Travel) with funny memory tricks and real movie quotes
- **20 Essential Daily Phrases** — The phrases every English speaker uses, with usage tips and natural responses
- **Role Play Scenarios** — Practice ordering food, job interviews, asking for directions, and work meetings with authentic New York dialogues
- **Grammar Lessons** — Fix the 7 most common mistakes (articles, conditionals, tense, and more) with clear examples
- **Pronunciation Guide** — Master the sounds that trip up most learners
- **Sentence Checker** — Paste a sentence and get instant grammar feedback
- **AI Coach "Alex"** — Live conversation practice powered by Claude (requires Anthropic API key)

## Quick Start

```bash
# Install dependencies (only needed for AI chat mode)
pip install -r requirements.txt

# Launch the interactive menu
python main.py

# Or use direct commands:
python main.py plan          # See the full 7-day immersion plan
python main.py plan 3        # See Day 3 specifically
python main.py vocab work    # Work vocabulary (5 words + memory tricks)
python main.py vocab social  # Social vocabulary
python main.py vocab travel  # Travel vocabulary
python main.py phrases       # All 20 essential phrases
python main.py quiz          # Vocabulary quiz
python main.py roleplay      # List all role play scenarios
python main.py roleplay ordering_food   # NYC restaurant scenario
python main.py roleplay job_interview   # Job interview in Brooklyn
python main.py roleplay asking_directions  # Getting around NYC
python main.py roleplay work_meeting    # Professional meeting
python main.py grammar       # All 7 grammar lessons
python main.py pronunciation # Pronunciation guide
python main.py chat          # Chat with AI coach Alex (needs API key)
```

## AI Coach Setup

To activate the live AI conversation coach (Coach Alex):

```bash
export ANTHROPIC_API_KEY=your_key_here
python main.py chat
```

The coach uses Claude to:
- Hold natural conversations in English
- Gently correct grammar mistakes in real time
- Introduce vocabulary with memory tricks
- Role play real-life scenarios
- Give pronunciation feedback

## Project Structure

```
├── main.py                  # Entry point & interactive menu
├── language_coach/
│   ├── immersion_plan.py    # 7-day structured study plan
│   ├── vocabulary.py        # Themed vocabulary with memory tricks
│   ├── phrases.py           # 20 essential daily phrases
│   ├── roleplay.py          # Interactive scenario practice
│   ├── grammar.py           # Grammar lessons & pronunciation
│   └── coach.py             # AI-powered coach (Claude API)
└── data/
    ├── vocabulary.json      # 15 words across 3 themes
    ├── phrases.json         # 20 essential phrases with examples
    └── scenarios.json       # 4 real-life dialogue scenarios
```
