# Round 1 Python challenge

Thanks for interviewing with us. This repository holds the coding exercise for your first technical interview.
You'll solve it live while sharing your screen, then open a pull request.

There are two parts:

1. `warmup.py`: a short algorithm problem (about 10 minutes).
2. `challenge.py`: a practical problem, with follow-up requirements added during the interview (about 20 minutes).

This week's problems: `longest-streak` and `crew-checkins` (week 2026-W51). Your copy keeps these problems even if this template changes later.

## Before the call (about 10 minutes, on the day of your interview)

Please do this as soon as you get this link, and at least 30 minutes before the call. If you get stuck, don't worry: we'll finish setup together at the start of the call.

1. Click **Use this template** > **Create a new repository**. Create it under your own GitHub account and make it **public**.
2. Clone your new repository and open it in the editor you normally use.
3. Make sure you have Python 3.10 or newer, then set up a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. Run the tests:

   ```bash
   pytest
   ```

   You should see **1 passed** and some **failed** tests. That means your setup works. The failing tests are the problems you'll solve in the interview.
5. Reply to the interview email with the link to your repository before the call.

Please don't start solving the problems before the call. We're interested in how you approach it, not in a finished answer.

## During the interview

1. Share your whole screen.
2. Create a branch: `git checkout -b solution`
3. Solve `warmup.py` first, then `challenge.py`. Ask questions whenever you like, and commit as you go.
4. Your interviewer will add follow-up requirements to `challenge.py` as you go.
5. Push your branch and open a pull request **into your own repository's `main` branch**. GitHub Actions will run the tests on it.

## AI tools

During the live session, please don't use AI assistants (Copilot, ChatGPT, Cursor and similar). Looking up syntax in the Python docs or a search engine is fine.
