# 🏗️ CE Officers Club: Daily Civil Engineering MCQ Bot

An automated Telegram bot that generates **5 civil engineering MCQs every day** with the Gemini API and posts them as quiz polls to a Telegram channel. It runs on GitHub Actions, so it works without any server, and the whole stack uses free tiers.

📢 **Channel:** https://t.me/ceofficersclub


## Why I built this

Students preparing for civil engineering government exams (SSC JE, RRB JE, GATE, state PSC AE/JE) need daily practice across a very wide syllabus. This bot posts fresh questions every morning and rotates through the whole syllabus, so no topic is skipped.

## Features

- **5 new MCQs daily**, posted as Telegram quiz polls with the correct answer and a short explanation
- **44 topics** covering building materials, structures, geotechnical, water and environment, transportation, surveying, estimation and general awareness
- **Topic rotation by date**, so every topic comes up once before any repeats
- **Exam-style questions** (numerical, conceptual and IS-code based)
- **Validation:** every question is checked for 4 options, a valid answer index and Telegram's length limits before posting
- **Retries:** failed AI calls are retried 3 times
- **No repeats:** posted questions are saved to `posted.json`, and the AI is told to avoid recent ones
- **Fully automatic** with a GitHub Actions schedule, even when my PC is off

## How it works

```
GitHub Actions (daily timer)
        │
        ▼
 pick today's topic ──► Gemini API generates 5 MCQs as JSON
                                   │
                                   ▼
                      validate each question (format + length)
                                   │
                                   ▼
                      Telegram Bot API: send quiz polls
                                   │
                                   ▼
                      save posted questions to posted.json
```

## Tech stack

- **Python 3.12**
- **Google Gemini API** (`google-genai`) for question generation
- **Telegram Bot API** (`sendPoll`, quiz type)
- **GitHub Actions** for scheduling and hosting
- **pytest** for tests

## Project structure

```
ce-mcq-bot/
├── .github/workflows/main.yml   # daily schedule
├── src/
│   ├── generator.py             # calls Gemini, validates and retries
│   ├── telegram_bot.py          # posts quiz polls
│   └── main.py                  # topic rotation and posting loop
├── tests/
│   └── test_generator.py
├── posted.json                  # questions already posted
├── requirements.txt
├── .env.example
└── README.md
```

## Schedule

The workflow runs daily at **02:30 UTC (8:00 AM IST)**. GitHub may start scheduled runs a few minutes late. You can also start a run manually from **Actions → Daily MCQ Post → Run workflow**.

## Run locally

1. Clone the repo and open the folder:
   ```bash
   git clone https://github.com/rajronge69/ce-mcq-bot.git
   cd ce-mcq-bot
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate      # Windows (Git Bash)
   # source venv/bin/activate        # macOS / Linux
   ```
3. Install the libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a bot with [@BotFather](https://t.me/BotFather) and add it as an **admin with "Post messages"** to a **private test channel**.
5. Get a free API key from [Google AI Studio](https://aistudio.google.com).
6. Copy `.env.example` to `.env` and fill it in:
   ```
   GEMINI_API_KEY=your_key
   GEMINI_MODEL=gemini-3.5-flash-lite
   TELEGRAM_BOT_TOKEN=your_bot_token
   TELEGRAM_CHAT_ID=your_channel_id
   ```
   Model names change over time. If you see a "model not found" error, check the current names in AI Studio and update `GEMINI_MODEL`.
7. Run it:
   ```bash
   python src/main.py
   ```

## Deploy on GitHub Actions

1. Push the repo to GitHub.
2. In **Settings → Secrets and variables → Actions**, add these **secrets**: `GEMINI_API_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`.
3. Add this **variable**: `GEMINI_MODEL` (for example `gemini-3.5-flash-lite`).
4. In **Settings → Actions → General → Workflow permissions**, choose **Read and write permissions**. This lets the workflow save `posted.json`.
5. Run the workflow once manually to test, and then it runs every day on its own.

## Vacancy alerts while your PC is off

`vacancy_bot.py` has its own GitHub Actions workflow at `.github/workflows/vacancy.yml`.
After this workflow is pushed to the repository's default branch, GitHub runs it on a
five-minute schedule without relying on your computer. It needs the Actions secrets
`GEMINI_API_KEY`, `TELEGRAM_BOT_TOKEN`, and `TELEGRAM_CHAT_ID`; `ADMIN_CHAT_ID` is optional.
The Gemini model can be set as the `GEMINI_MODEL` Actions variable.

The bot checks SSC, UPSC, MPSC, RRB Mumbai, Assam PSC, Bihar PSC, Chhattisgarh PSC,
Goa PSC, Haryana PSC, Kerala PSC, Madhya Pradesh PSC, Manipur PSC, Meghalaya PSC,
Odisha PSC, Rajasthan PSC, Sikkim PSC, Tripura PSC, and West Bengal PSC. It posts only
new notices it can read and identifies as relevant to civil engineering. An empty or
unchanged listing does not generate a post. Other organizations, including Deendayal
Port Authority, are not monitored unless added to the bot configuration.

The workflow saves `seen_v2.json` back to the repository after each scheduled run so
new notices are processed once across separate cloud runs. The first cloud run creates
a baseline from the notices currently listed and does not post those older notices.
To run a safe reader-only check manually, open **Actions → Vacancy Watch → Run workflow**
and leave **Test only** enabled. Scheduled runs process new notices and can post them.
Scheduled jobs can start late during GitHub Actions load, so the five-minute interval
is a target rather than a guaranteed exact delivery time.

Keep `.env` out of Git; put API credentials in GitHub Actions secrets instead.

## Run the tests

```bash
python -m pytest
```

## Limitations

- Questions are generated by an AI model and **can contain mistakes**, especially numerical ones. Answers should be reviewed before relying on them for exam preparation.
- The free Gemini tier has rate limits, so a run can fail on a busy day.
- Google can retire model names, in which case the `GEMINI_MODEL` variable must be updated.
- GitHub pauses scheduled workflows on repositories with no activity for 60 days.
- Scheduled vacancy checks depend on GitHub Actions being enabled for the repository and
  the required Actions secrets being configured.

## What I learned

- Prompting an LLM to return **strict JSON** and validating it before use
- Building a **retry and validation** layer around an unreliable external API
- Using the **Telegram Bot API** for quiz polls
- Scheduling and hosting an automation for free with **GitHub Actions** cron
- Keeping secrets out of Git with `.env` and GitHub Secrets
- Resolving Git merge conflicts when a workflow commits to the same repo

## Future improvements

- A `/quiz <topic>` command so users can request questions on demand
- Hindi and Marathi explanations
- Difficulty levels and a weekly score summary
- An automatic answer double-check step to catch wrong answers

## Author

Built by **Raj Ronge** ([@rajronge69](https://github.com/rajronge69)).
