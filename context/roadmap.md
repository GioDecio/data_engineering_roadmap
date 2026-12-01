# Roadmap (draft)

The big picture only. Detailed planning happens one week at a time in
`weekly_plans/`; each phase starts only when the previous one's exit check is met,
not on a date.

Target: data engineer roles that are engineering-heavy, moving towards data + AI
engineering (systems that use LLMs/agents). Stretch target: AI labs such as Anthropic,
whose coding interviews reportedly favour practical, level-based system building
and clear explanations over algorithm tricks.

## Phase 1: patterns (now → review late Feb 2027)
- LeetCode Easy/Medium, one pattern per week, in the order in `CLAUDE.md`.
- Aptitude quiz on Wed and Sat.
- **Exit check (Feb review):** Easy < 20 min; Medium on known patterns < 40 min;
  complexity explained out loud without hesitation.

## Phase 2: practical engineering (from Mar 2027)
- **"Build a small system in levels"**: one spec that grows in 3–4 levels, timed,
  with tests and readable code. Examples:
  - key-value store → keys that expire → history of values → snapshots;
  - bank ledger → transfers → scheduled payments → account merging;
  - rate limiter → per-user limits → sliding window → stats.
- SQL sessions (interviews for data roles weigh SQL heavily).
- Occasional mock interviews: solve and explain out loud under time.
- LeetCode in maintenance mode: redos + 1–2 new problems a week.
- Start sending some applications: real interviews are practice too.

## Phase 3: AI engineering problems (later; decide at the end of Phase 2)
Small level-based systems built with the Claude API, for example:
- a tool-use loop: an agent that calls 2–3 Python functions to answer questions;
- retrieval over a small document set, plus a simple evaluation of the answers;
- a data pipeline that cleans and validates data an agent then uses;
- an evaluation harness: fixed test questions, scoring, comparison between versions.

The Anthropic certification is studied separately (not planned in this repo);
this phase is the hands-on counterpart.

## Decisions
- **SQL:** starts in Phase 2, not before.
- **LeetCode Hard:** none in Phase 1. In Phase 2, one every two weeks, only on a
  pattern that is already solid, inside the maintenance slot. Time-boxed at
  45 min, hints allowed after 25: it's for learning how patterns combine, not a
  test. If the Feb exit check isn't met, no Hards until it is.
