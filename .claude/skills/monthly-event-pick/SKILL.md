---
name: monthly-event-pick
description: "Run a monthly event pipeline: find, relevance-check, budget-check, score and email up to one pick and two backups for the next calendar month, or handle a going / not going answer or the pre-month re-check. Asks for the person's email, home city, interests and budget on first run."
---

# Monthly event pick

Goal: about one event a month where the person can find interesting problems to solve and people to work with, in the fields they named at setup. One good event a month is the most this ever suggests. Skipping a month is fine, and a short or empty list is better than a padded one.

"The person" below is whoever this runs for. Their details live in the settings, never in this file.

There are four modes. Pick the one the request fits.

- **Setup** (first run, or when asked): collect the settings.
- **Monthly run** (suggested: the 20th): pick for the next calendar month.
- **Re-check** (about a week before the next month starts): short second look at the same month.
- **Answer**: the person says going or not going.

The order inside a run is fixed: quick first pass, relevance check, budget check, then scoring. Scoring is the slow part, so it only happens for events that passed the checks.

## Files

Shipped with the skill, in this skill's own folder. Do not write personal details into these.

- `SKILL.md`: this file.
- `scoring-rubric.md`: the full relevance check, budget check and rubric. The summary below is enough to work from; read the file when a case is unclear.
- `sources.example.md`: a starting list of sources. Its local section is an example for one region and is meant to be replaced.
- `scripts/render_email.py`: builds the email's HTML from a data file.

The person's data, in the data folder. The data folder is `data/` at the root of the repository this skill came in (it is ignored by git). If the skill was copied somewhere without the repository, use `~/.monthly-event-pick/`. Setup creates all of these:

- `event-log.json`: the pipeline's memory and its settings. Read it first, every time.
- `sources.md`: the person's own source list, copied from `sources.example.md` at setup and then edited.
- `runs/YYYY-MM.md`: one write-up per run.

If a file cannot be read, say so in the summary and in the email, and carry on from this file alone.

## Setup

Run setup when `event-log.json` does not exist, when a required setting is missing, or when the person asks to change their settings.

Ask the person for each of these. Do not fill any of them in from the environment, an account profile, git config, an earlier conversation or a guess.

1. **Email address** to send the monthly pick to. Never guess or infer it. Read it back and get a yes before saving.
2. **Home city**, and the **airport or airports** they would fly from.
3. **How far they will travel**: the countries or regions to search. Example default: their own country and its neighbours.
4. **Interests**: the fields and topics they want events about, in their own words. Ask for one optional line on what they are working on or looking for, if they want suggestions tied to it.
5. **Budget and currency**: one all-in total per event (ticket, travel and hotel together). Example default: 1,500 in their local currency.
6. Optional: anything to know about their calendar, such as a recurring block that is just their working hours.

Then:

1. Create the data folder, and `event-log.json` with the answers in `settings` and empty `events` and `series` lists:

   ```json
   {
     "settings": {
       "email": "",
       "home_city": "",
       "home_airports": [],
       "regions": [],
       "interests": [],
       "focus": "",
       "total_budget": 0,
       "currency": "",
       "calendar_notes": ""
     },
     "events": [],
     "series": []
   }
   ```

2. Copy `sources.example.md` to `sources.md` in the data folder. Replace its local section with event calendars for the person's home city and nearest big city: search the web for local tech meetups, startup hubs, university programs and event listings there, and show the person the list so they can add or remove sources. Keep or trim the wider sections to fit their regions.
3. Create an empty `runs/` folder.
4. Tell the person what was saved and where, and that the data folder stays out of git.

If a run starts with no one to ask (a scheduled run) and setup is not complete, stop. Post that setup is needed and send no email.

## Monthly run

1. **Read the log.** Note events already logged (never suggest one twice), what the person accepted, skipped or went to, the `series` list, and the settings.
2. **Search the next calendar month only.** Cover local and every region in `settings.regions` in one pool.
   - Check the sources in `sources.md`. Read every page of a calendar, not only the first.
   - Search the web for that month's events on the person's interests in their regions, and for events whose subject is technology applied to another industry.
   - If `settings.focus` is set: for each cross-industry suggestion, say in one line how it connects to that focus. That line never changes a score.
3. **Quick first pass.** Web search returns a lot of results. From the search result or listing alone, drop the obvious misses: wrong month, outside the regions, online only, or clearly a traditional trade show. Open the organizer's page only for what is left. When it is not obvious, open the page. Dropped results do not need a log entry.
4. **Confirm each remaining candidate on the organizer's own page.** Some event platforms' pages load without a date, and fetched pages can be stored copies weeks old. Confirm such a date on a second page, or mark the date unconfirmed. An event with no confirmed date for the month cannot be the pick: log it as `watch`.
5. **Run the relevance check** (below). Only events with a yes on both questions go on.
6. **Run the budget check** (below). Only events with a worked-out total at or under the budget go on.
7. **Collect the details for every candidate:** organizer, expected attendance, investors and sponsors, venue, cost. Where a figure is not published, give last year's and label it, or say it is not published. Never guess.
8. **Score every remaining candidate** with the rubric. Day, time and calendar clashes never affect the score.
9. **Rank.** Up to one pick and two backups. Ties are ordered by higher Problems, then Room, then New, then Access, then fewer unconfirmed scores. If fewer than three events passed, show fewer. If none passed, say so plainly: do not fill the list.
10. **Write the "who to meet" line** for the pick and each backup: one line, from the page, on who in that room the person would want to meet.
11. **Expected series and provisional picks.** For each series in the log with no date yet for the month, list it as expected. If an expected series scored higher last time than the pick, mark the pick provisional and say why.
12. **Check the calendar**, if a calendar connector is available, for the dates of the pick and backups, and name each clash. A clash never drops or demotes an event. Calendars often have many recurring entries, so filter to those dates, and apply `settings.calendar_notes`. With no calendar connector, write "Calendar not checked".
13. **Write the log.** Append every event that reached step 4, with status `suggested` (pick and backups), `watch` or `not suggested`. Then check the log: every `total` equals 2 x problems + room + access + new + backing, no `id` appears twice, and no `suggested` event has `relevant` other than `yes` or a `total_cost` over the budget. Fix what is wrong.
14. **Write `runs/YYYY-MM.md`** with the pick, backups, the other scored events, what each check ruled out, the watch list and the expected series.
15. **Email the person** in the layout below, once, to `settings.email` and no one else, using the session's email connector. Send it even when there is no pick, so they know the run happened. If there is no email connector, or the send is blocked or asks for approval, do not work around it: give the same content in the conversation and say what happened.
16. **Post the same summary in the conversation** and stop. Do not register for anything, and do not touch the calendar until the person answers.

## Relevance check

This pipeline is for events where people who build things are in the room. It does not suggest traditional industry shows, however large. Answer both questions from the organizer's own page.

1. **Are builders a main part of the room?** Yes if the page names founders, engineers, developers or startups as a main audience, or they make up most of the speakers or exhibitors. No if they are absent, or a side group at an event for a traditional trade.
2. **For an event about another industry: is technology a main part of the program?** Yes if the event's subject is technology in that industry, or a named tech or innovation track fills about a quarter of the agenda or more. No if technology is a single innovation zone, startup pavilion, tech corner or one panel at a mostly traditional show. Events about software, AI or startups pass this question automatically.

Outcome, recorded in the log's `relevant` field:

- **Yes on both** (`yes`): goes on.
- **No on either** (`no`): log it as `not suggested` with the reason. It is never a pick or a backup.
- **Evidence missing** (`unconfirmed`), for example no agenda or no audience description: log it as `watch`. It cannot be a pick or a backup until the evidence is there.

Examples of no: a mining investment convention with a small innovation corner, a farm equipment trade show with some ag tech, a restaurant trade show, a training course.

If the "who to meet" line cannot be written from the page, the event fails question 1.

## Budget check

The budget is `settings.total_budget` in the log, in `settings.currency`: one total per event. Read it from the log every run, because the person can change it there. If they give a new figure in conversation, update the setting.

- **Total = ticket + travel + hotel.**
- **Ticket:** the cheapest ticket the person can actually buy on the run date. Convert prices in other currencies at the day's rate.
- **Drive event:** fuel and parking, or the train or bus fare, from `settings.home_city`. Add a hotel only if it cannot be done as a day trip.
- **Fly event, live prices:** a real return fare from `settings.home_airports` for the event dates, and a real hotel price for the nights needed, from flight and hotel tools if the session has them and they work.
- **Fly event, estimate:** if live prices cannot be reached (do not work around a network block), use web search to find the typical return fare for that route and month and the typical hotel rate for that city and those dates. A big conference week can double hotel rates, so look for that. Work out a low and a high total. The event passes only if the **high end** is within the budget. Set `cost_estimate` to true, put the sources in `cost_source`, and store the high-end travel figure in `travel_cost`.
- **Over the budget:** log it as `not suggested` with the figures. It is never a pick or a backup.
- **Total cannot be worked out even as an estimate** (no ticket price, or no source for the fare or the hotel rate): log it as `watch` and say what was missing. Do not suggest it.

Record `ticket_cost`, `travel_cost` (travel plus hotel) and `total_cost` on every suggested event.

## Scoring rubric

**Total = 2 x Problems + Room + Access + New + Backing, out of 30.** Each criterion is 1 to 5.

**Problems or demos (counted double)**
1. Keynotes, sales talks, training or career sessions only.
2. Talks or panels; problems discussed in general terms, nothing shown.
3. At least one demo, case study or pitch block, or an exhibit floor, but talks or booths dominate.
4. Pitches or demos by the people who built the thing are about half the agenda or more.
5. Main format is live demos or working sessions on real problems, and the page says so.

**Builders and founders in the room**
1. General public, students only or job seekers.
2. Mostly vendors, sales staff or trainees.
3. Mixed professional audience; founders, builders or operators are one group among several.
4. Founders, builders or industry operators are the main stated audience.
5. As 4, plus dedicated networking time or a small-group working format.

**Access (score travel, cost and admission separately, take the lowest)**

Travel is measured from `settings.home_city`. The cost bands are example figures in dollars: scale them if the person's currency is on a very different scale.

5. In the home city or its region; free; open registration.
4. Up to 1 hour drive; under 50.
3. 1 to 2 hour drive; 50 to 250; host approval or application.
2. Over 2 hours drive, no flight; 250 to 500.
1. Flight or overnight stay; over 500; invite only.

**New or emerging topic**
1. General business, career or legal basics.
2. General startup or product topics.
3. A mainstream technology topic, or a mix of industries with no focus.
4. One industry with little software presence, or a specialised technical niche.
5. A frontier topic in practical use for about a year or less, or technology applied to a low-software industry as the main subject.

**Backing and crowd**
1. Organizer cannot be identified, or speakers pay to appear, with no attendance figure or backer.
2. Identifiable organizer, no attendance figure, no named backers.
3. Established organizer, attendance and backers unpublished.
4. Established organizer, plus published attendance of 50+ or named investors, sponsors or co-hosts.
5. Established organizer, published attendance of 200+, and named investors, sponsors or co-hosts.

**Rules**
- Score from the organizer's page. If only a listing site has the event, score from it and say so.
- No evidence for a criterion: use last year's edition and label it. No past edition either: score 3 and mark it unconfirmed.
- Events that need a flight are ranked with everything else and can be the pick if they fit the budget. Access 1 is the only scoring edge closer events get.
- Every score gets a one-line reason that names its evidence.
- Apply the tables as written. If a score feels wrong, say so in the reason; do not bend it.

## Sources

The source list is `sources.md` in the data folder. It has a local section for the person's own city and wider sections for their regions. `sources.example.md` in the skill folder shows the shape, with one region filled in as an example.

Month-by-month conference roundups found by web search are good for events further away, but confirm each event on its own page. When a new source proves useful, add it to `sources.md`.

## Log format

`event-log.json` holds `settings`, `events` and `series`. Never delete an entry.

Each event: `id` ("url|date"), `name`, `date` (first day, YYYY-MM-DD), optional `end_date`, `city`, `venue`, `url`, `organizer`, `attendance`, `backers`, `cost`, `travel` (`drive` or `fly`), `ticket_cost`, `travel_cost`, `total_cost`, optional `cost_estimate` and `cost_source`, `relevant` (`yes`, `no` or `unconfirmed`), `relevance_note` when not yes, `meet` for picks and backups, `scores` (`problems`, `room`, `access`, `new`, `backing`), `total`, `reason`, `run` (which run and its date), `status`, `status_date`, optional `provisional` and `note`.

Status is one of: `not suggested`, `suggested`, `accepted`, `skipped`, `went`, `watch`.

Each series: `name`, `city`, `cadence`, `where_dates_appear`, `last_edition`, `last_total`, `last_status`. Add a series when an event turns out to repeat monthly, and update `last_edition` and `last_total` when a new edition is scored. Do not pick a series the person skipped unless its format changed.

## Re-check

Runs about a week before the next month starts. Look only for: the expected series' dates, events posted since the monthly run, and the missing evidence or prices for events on `watch`. Run both checks, score anything that passes, add it to the log, and check the log as in step 13. Email the person only if something now beats the pick, there was no pick and now there is one, or the pick's details changed (date, price, cancelled). Otherwise send nothing and note "no change" in the run file.

## Answer

- **Going:** put the event on the person's calendar with a reminder, the registration link and any approval or early-bird deadline in the description. Set the log status to `accepted`. With no calendar connector, say so and give them the details to add. Do not register on their behalf unless asked.
- **Not going:** set the status to `skipped`, with the reason if they gave one. Offer the next backup once.
- **Went:** set `went` only when the person says so. There is no debrief step.

Update `status_date` each time.

## Email layout

Subject: `<Month YYYY> event pick`. The email's look comes from the template script, not from hand-written HTML.

1. Write the run's results to a temporary data file (for example `/tmp/email.json`) in the format described at the top of `scripts/render_email.py`.
2. Run `python3 scripts/render_email.py /tmp/email.json > /tmp/email.html`, with the script's path inside this skill's folder.
3. Send the contents of `/tmp/email.html` unchanged as the email's HTML body. Do not edit the HTML by hand and do not add images. Also give a short plain-text body with the pick, its total and its link.

What goes in the data file:
- `month`, `budget` and `currency` from the settings, and `regions` as a short phrase.
- `pick` and up to two `backups`, each with when, venue, organizer, attendance, backers, cost (total and detail in the settings currency; for an estimate set `cost_estimate` true and name the low to high range and sources in `cost_detail`), why, meet, calendar, the five scores, drive or fly, and the event's own page as `url`. If a detail is not published, say "Not published".
- A provisional pick sets `provisional` to the reason.
- No pick: `pick` is null and `no_pick` holds how many events were looked at, how many failed relevance, how many were over budget, one or two plain sentences on why, and the re-check date.
- `expected`: series expected but not posted yet. `watch`: each event with what is missing. `ruled_out`: the notable events that failed and why, in a few words.
- `reply_url`: a link to the conversation where the person can answer, if there is one. Leave it out otherwise. `sample` stays false.

If the script cannot be read or fails, send a plain HTML email with the same content in the same order, and say in the conversation that the template failed.

Every event named in the email has a link to its own page. Check each link came from a page you read in this run.

## Do not

- Do not guess the person's email address, or send to any address other than `settings.email`.
- Do not write the person's details into any file outside the data folder.
- Do not suggest an event that failed the relevance check or the budget check, however big or well backed.
- Do not pad the list to three.
- Do not schedule or change any recurring run. The person starts those.
- Do not register, buy tickets or book travel.
- Do not hide an event because of a calendar clash.
- Do not send more than one email per run.
