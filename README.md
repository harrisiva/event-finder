# event-finder

An agent skill that finds, checks and scores tech events once a month, and emails you at most one pick and two backups.

![How the monthly event pick works](docs/how-it-works.svg)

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
| `docs/how-it-works.svg` | The diagram above |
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

### What that costs on Claude Opus 5.6

This prices the token estimate above at the Claude API's list prices for Claude Opus 5.6 (`claude-opus-5-6`), in US dollars. It is an estimate built on an estimate, not a bill.

| | Low | Typical | High |
|---|---|---|---|
| Monthly run | about $2 | about $4 to $5 | about $11 |
| Re-check | about $0.40 | about $1 | about $2 |

Prices used, read from [Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing) on 27 Dec 2026, per million tokens: $4 input, $5 cache write (5 minute), $0.20 cache read, $20 output. Web search on the API is $10 per 1,000 searches and is included above. Fetching a page has no fee beyond its tokens.

How each part is priced:

- **New content** (search results, pages, the skill files) is charged once at the cache write price: about 110,000 to 575,000 tokens for a monthly run, so $0.55 to $2.90.
- **Re-read content** is charged at the cache read price on every later step: about 3 to 30 million tokens, so $0.60 to $6.00.
- **Output** is charged at the output price. This assumes 20,000 to 75,000 tokens: the log, run file and email data, plus the short notes and tool calls on each step. That is $0.40 to $1.50.
- **Searches:** 15 to 30 at one cent each, so $0.15 to $0.30.
- **Typical monthly run:** 20 searches, 40 pages at about 5,000 tokens each, 75 steps, a conversation that averages about 150,000 tokens, and 40,000 tokens of output. That is about 250,000 new tokens ($1.25), 11 million re-read ($2.20), output ($0.80) and searches ($0.20).

Things that move the number:

- **Caching matters most.** Without prompt caching, the re-read tokens are charged at the full $4 input price, and a monthly run would cost roughly $12 to $120. Agents such as Claude Code cache by default, but a step that waits longer than the cache lifetime pays to write the cache again.
- The token counts assume about 4 characters a token. Recent Claude models count roughly 30 percent more tokens for the same text, so the cost could be that much higher.
- Other models scale with their prices. The pricing page lists them.
- On a Claude subscription plan you are not billed per token. A run counts toward your plan's usage limits instead.

After your first run, check the usage your agent reports for that session and trust it over these tables.

## Privacy

Your email address, home city and event history stay in `data/` on your machine. That folder is in `.gitignore`. Nothing personal belongs in the skill files.
