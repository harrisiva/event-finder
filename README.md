# event-finder

An agent skill that finds, checks and scores tech events once a month, and emails you at most one pick and two backups.

```mermaid
flowchart TD
    S[Search next month's events] --> Q[Quick first pass<br/>drop wrong month, wrong region, online only]
    Q --> R{Builders in the room?}
    R -- no --> X[Ruled out or on watch]
    R -- yes --> B{Within your all-in budget?}
    B -- no --> X
    B -- yes --> SC[Score out of 30]
    SC --> E[Email: one pick, up to two backups]
    E --> A{Going?}
    A -- yes --> C[On your calendar with a reminder]
    A -- no --> N[Next backup offered once]
    E -. about a week before the month .-> RC[Re-check: new events, missing dates and prices]
    RC -. only if something changed .-> E
```

## What it does

- Looks at one calendar month at a time, across your own city and the regions you are willing to travel to.
- Drops traditional trade shows. An event has to have founders, engineers or other builders as a main part of the room.
- Works out an all-in cost for each event (ticket, travel and hotel) and drops anything over your budget.
- Scores what is left out of 30 with a fixed rubric, so the same event page gets the same score every time.
- Emails you one pick and up to two backups, with the organizer, expected attendance, backers, venue, cost and who you would want to meet there. If nothing clears the bar, it says so and does not pad the list.
- When you say you are going, it puts the event on your calendar with a reminder. It never registers, buys tickets or books travel.

## What you need

- An agent that can load skills from `.claude/skills/`, such as [Claude Code](https://claude.com/claude-code).
- Web search and page fetching.
- Python 3, for the script that builds the email. It uses the standard library only.
- An email connector to send the pick, and a calendar connector to check clashes and add accepted events. Both are optional: without them the agent gives you the results in the conversation.
- Flight and hotel price tools are optional. Without them, travel costs are estimated from web search and labelled as estimates.

## Getting started

1. Clone this repository and open your agent in the folder.
2. Ask it to "set up the monthly event pick". It will ask you for:
   - the email address to send picks to (it never guesses this)
   - your home city and the airports you fly from
   - how far you will travel
   - your interests
   - your all-in budget per event and its currency (for example 1,500 CAD)
3. It saves your answers and an empty event log in `data/`, which git ignores, and builds your own source list for your city.
4. Ask it to "run the monthly event pick" whenever you like. To make it regular, schedule a run on the 20th of each month and a re-check about a week before the month ends. The skill never sets up a schedule on its own.

## What is in the repository

| Path | What it is |
|---|---|
| `.claude/skills/monthly-event-pick/SKILL.md` | The skill: setup, the monthly run, the re-check, and going or not going |
| `.claude/skills/monthly-event-pick/scoring-rubric.md` | The full relevance check, budget check and scoring tables |
| `.claude/skills/monthly-event-pick/sources.example.md` | A starting source list. The local section is an example for one region; setup replaces it with sources for your city |
| `.claude/skills/monthly-event-pick/scripts/render_email.py` | Builds the email's HTML from the run's results |
| `AGENTS.md` | Instructions for an agent working in this repository |
| `data/` | Yours, created at setup and never committed: settings, event log, source list and run write-ups |

## Changing it for yourself

- **Sources:** edit `data/sources.md`. Add the meetup groups, hubs and calendars for your own city.
- **Budget, interests, regions:** tell the agent, or edit `settings` in `data/event-log.json`.
- **What counts as a good event:** the rubric is in `scoring-rubric.md`, with a summary in `SKILL.md`. Change both together.

## Token usage (an estimate, not a measurement)

No run has had its token usage recorded yet, so these figures are worked out from things that can be counted, not measured. The number of event pages read is the main driver.

| | Assumptions | New tokens read and written | Total input, counting re-reads |
|---|---|---|---|
| Monthly run | 15 to 30 searches at 1,500 to 3,000 tokens of results each; 25 to 60 pages opened at 3,000 to 8,000 tokens each; 50 to 100 steps | about 120,000 to 600,000 | about 3 to 30 million |
| Re-check | 5 to 10 searches; 5 to 15 pages; 15 to 30 steps | about 40,000 to 170,000 | about 0.4 to 3 million |

- The skill's own files are about 46,000 characters, roughly 12,000 tokens if all four are read, counted at about 4 characters a token.
- "New tokens" counts each search result, page and file once, plus about 10,000 to 25,000 tokens of writing (the log, the run file, the email data).
- "Total input" is the larger and more honest figure for cost. An agent re-reads everything so far on every step, so the total is roughly the number of steps times the average size of the conversation. With prompt caching, most of those re-read tokens are charged at the cheaper cached rate.
- For scale: one test month that reused earlier findings ended with 13 events in the log. A fresh run in a busy month will read more pages than that.

After your first run, check the usage your agent reports for that session and trust it over this table.

## Privacy

Your email address, home city and event history stay in `data/` on your machine. That folder is in `.gitignore`. Nothing personal belongs in the skill files.
