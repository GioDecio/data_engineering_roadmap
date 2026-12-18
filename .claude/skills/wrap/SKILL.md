---
name: wrap
description: End-of-session routine for this learning repo. Use when the learner types /wrap or says the session is over ("chiudi", "fine sessione", "wrap up"): run the day's tests, write the 3-line log, tick the day in the week plan, commit on main, and give the push command.
---

# Wrap up a study session

The learner is tired at this point: do the steps, keep questions to a minimum,
and keep the final message short. Reply in the language he is writing in;
file contents stay in English.

## 1. Find today's work
- `git status --short` and the conversation: which exercise files changed today
  (usually `data_structures_and_algorithms/exercise_with_ai/_N_name.py` and
  `test_N_name.py`).
- Today's row in the plan imported via `context/current_week.md`.
- If it's unclear what was done today, ask one short question.

## 2. Run the tests
- From `data_structures_and_algorithms/exercise_with_ai/`:
  `uv run pytest test_N_name.py -q` for each exercise touched today.
- If any fail: say which ones, and ask whether to commit anyway. Don't fix code.

## 3. Write the log
- Coding day: add an entry to
  `data_structures_and_algorithms/exercise_with_ai/log.md` (never in the
  exercise file), newest first, under today's `## YYYY-MM-DD` heading:
  ```
  ### <Problem> (LC <n>): [_N_name.py](_N_name.py)
  - **Time:** ... min, alone / with hints
  - **Pattern:** ...
  - **Mistakes:** ...
  - **Complexity:** time ..., space ...
  ```
  If today's entry is already there, don't write it twice.
  Use what was said in the session. If pattern or complexity weren't discussed,
  ask him for them: don't invent them. A redo gets a one-line log only if
  something new came up.
- Quiz day: save the full quiz in `quizzes/YYYY-MM-DD.md` (questions,
  his answers, correct answers, the trick for each, score, missed types), like
  the existing files there, and add one line to the week plan under the quiz
  section: `- <date>: score X/10; missed: <question types>`, linking the file.

## 4. Tick the plan
- In the current week's plan, set today's row to `[x]`.
- Mark anything planned but not done honestly (e.g. "Redo: skipped"). Don't
  move it to another day: the plan says skipped items are not carried over.
- If today is Saturday (last session of the week), remind him to write the next
  week's plan and the History line in `context/current_week.md`. Offer to draft
  them; don't do it unasked.

## 5. Commit
- Commit directly on `main` (allowed in this repo).
- Stage only today's exercise/test files, `log.md` and `context/` changes. Never stage
  `CLAUDE.md`, `.claude/settings.local.json`, `.env` or `scratch/`.
- Message: conventional prefix, e.g. `feat: solve <problem>` or
  `docs: log <date> quiz`, plus the attribution lines required by the session.

## 6. Hand over
- Never run `git push`. End with the command for him: `git push`.
- Final message, at most 4 lines: tests result, what was committed, tomorrow's
  slot from the plan.
