# Agent instructions

This repository holds one skill, `monthly-event-pick`, in `.claude/skills/monthly-event-pick/`. It runs a monthly pipeline that finds tech events, checks them for relevance and budget, scores them, and emails the person at most one pick and two backups. Read `SKILL.md` in that folder before doing anything with events: it is the source of truth for how a run works.

## When someone asks you to use it

- "Set up", or any run where `data/event-log.json` does not exist: follow the **Setup** section of the skill. Ask the person for their email address, home city and airports, travel regions, interests, and budget and currency.
- "Run the monthly pick": follow **Monthly run**.
- "Re-check": follow **Re-check**.
- "Going" or "not going" to a suggested event: follow **Answer**.

## Rules that always apply

- **Never guess the email address.** Do not take it from git config, an account profile, the environment or an earlier conversation. Ask, read it back, and save it only after a yes. Send only to that address.
- **Personal data stays in `data/`.** That folder is ignored by git. Never write a name, email address, home city, employer, calendar detail or event history into a tracked file, and never commit `data/`.
- **No JSON data in the repository.** The log and settings are created on the person's machine at setup.
- Do not register for events, buy tickets or book travel.
- Do not create or change a schedule for the runs unless the person asks.
- Do not suggest an event that failed the relevance check or the budget check, and do not pad the list.

## Layout

- `.claude/skills/monthly-event-pick/SKILL.md`: the skill.
- `.claude/skills/monthly-event-pick/scoring-rubric.md`: the full checks and scoring tables.
- `.claude/skills/monthly-event-pick/sources.example.md`: starting sources. Its local section is an example for one region. Setup copies it to `data/sources.md` and replaces the local section with sources for the person's city.
- `.claude/skills/monthly-event-pick/scripts/render_email.py`: `python3 render_email.py data.json > email.html`. Standard library only. The data format is in its docstring.
- `data/`: created at setup. Holds `event-log.json`, `sources.md` and `runs/`.

## If you change the skill

- Keep it generic: no person, city or employer written into the skill, except inside the clearly labelled example section of `sources.example.md`.
- The rubric appears in full in `scoring-rubric.md` and in summary in `SKILL.md`. Change both together.
- Every file the skill mentions must exist in the repository or be created by setup.
- After changing `render_email.py`, run it on a small made-up data file with a pick and one with `"pick": null`, and check both produce HTML.
- Update the token estimate in `README.md` if the skill files grow a lot, or replace it with measured figures once a run has been measured.
