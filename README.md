# Round 1 Python challenge

Thanks for interviewing with us. This repository holds the coding exercise for your first technical interview.
You'll solve it live while sharing your screen, then open a pull request.

There are two parts:

1. `warmup.py`: a short algorithm problem (about 10 minutes).
2. `challenge.py`: a practical problem, with follow-up requirements added during the interview (about 20 minutes).

This week's problems: `longest-streak` and `crew-checkins` (week 2026-W51). Your copy keeps these problems even if this template changes later.

## Setup (at the start of the call, about 5 minutes)

Your interviewer will share this link during the call, and you'll set up while sharing your screen.
You'll need a GitHub account, git, and Python 3.10 or newer.

1. Click **Use this template** > **Create a new repository**. Create it under your own GitHub account and make it **public**.
2. Clone your new repository and open it in the editor you normally use.
3. Set up a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. Run the tests:

   ```bash
   pytest
   ```

   You should see **1 passed** and some **failed** tests. That means your setup works. The failing tests are the problems you'll solve next.

## During the interview

1. Share your whole screen.
2. Create a branch: `git checkout -b solution`
3. Solve `warmup.py` first, then `challenge.py`. Ask questions whenever you like, and commit as you go.
4. Your interviewer will add follow-up requirements to `challenge.py` as you go.
5. Push your branch and open a pull request **into your own repository's `main` branch**. GitHub Actions will run the tests on it.

## AI tools

During the live session, please don't use AI assistants (Copilot, ChatGPT, Cursor and similar). Looking up syntax in the Python docs or a search engine is fine.
