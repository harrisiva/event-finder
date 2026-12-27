# Event scoring rubric

Use this to score any candidate event. Two people applying it to the same event page should land on the same score.

**Total = 2 x Problems + Room + Access + New + Backing, out of 30.** Calendar clashes are never part of the score; name them next to the event.

"The person" is whoever the pipeline runs for. Their home city, airports, budget and currency are in `settings` in `event-log.json`.

## Relevance check (before any scoring)

Answer both questions from the organizer's own page. An event needs a yes on both to be scored as a possible pick.

1. **Are builders a main part of the room?** Yes if the page names founders, engineers, developers or startups as a main audience, or they make up most of the speakers or exhibitors. No if they are absent or a side group at an event for a traditional trade.
2. **For an event about another industry: is technology a main part of the program?** Yes if the event's subject is technology in that industry, or a named tech or innovation track fills about a quarter of the agenda or more. No if technology is a single innovation zone, startup pavilion, tech corner or one panel at a mostly traditional show. Events that are about software, AI or startups pass this question automatically.

- **Yes on both:** score it.
- **No on either:** log it as "not suggested" with the reason. It is never a pick or a backup, however large or well backed.
- **Evidence missing** (no agenda, no audience description): log it as "watch". It cannot be a pick or a backup until the evidence is there.

Examples of no: a mining investment convention with a small innovation corner, and a farm equipment trade show with some ag tech.

Every pick and backup also carries one line on who in that room the person would want to meet. If that line cannot be written from the page, the event fails question 1.

## Budget check (before any scoring)

The budget lives in `settings.total_budget`, in `settings.currency`, so it can change without touching this file. An example value is 1,500.

- Total = ticket + travel + hotel, per event.
- Ticket: the cheapest ticket the person can actually buy on the run date. Convert prices in other currencies at the day's rate.
- Travel for a drive event: fuel and parking, or the train or bus fare, from the home city. Add a hotel only if the event cannot be done as a day trip.
- Travel for a fly event: a real return fare from the home airports for the event dates, and a real hotel price for the nights needed. Look them up. Do not guess.
- Over the total: the event cannot be the pick or a backup. Log it as "not suggested" with the figures.
- If live fares or hotel prices cannot be reached, estimate instead: use web search to find the typical return fare for the route and month and the typical hotel rate for the city and dates (a big conference week can double it), and work out a low and a high total. The event passes only if the high end is within the budget. Label the cost as an estimate and name the sources.
- Total cannot be worked out even as an estimate (no ticket price, or no source for the fare or hotel rate): log it as "watch" and say what is missing. Do not suggest it.
- If fewer than three events pass, show fewer. Never fill the list.

## 1. Real problems or demos (counted double)

Evidence: the agenda, session titles and event description on the organizer's page; last year's recap if this year's agenda is not out.

| Score | What the page shows |
|---|---|
| 1 | No agenda item shows a product, a project or a problem. The format is keynotes, sales talks, training or career sessions. |
| 2 | Talks or panels on the topic. Problems are discussed in general terms and nothing is shown. |
| 3 | At least one scheduled demo, case study or pitch block, or a vendor exhibit floor, but talks or sales booths make up most of the event. |
| 4 | Pitches or demos given by the people who built the thing make up about half the agenda or more. |
| 5 | The main format is live demos, working sessions on real problems, or practitioners presenting unsolved problems, and the page says so in words (for example "demos, not slides"). |

## 2. Builders and founders in the room

Evidence: the "who attends" text, stated attendee numbers, the hosts, and attendance at past editions.

| Score | What the page shows |
|---|---|
| 1 | General public, students only, or job seekers. |
| 2 | Mostly vendors or sales staff, or attendees who are there for training. |
| 3 | A mixed professional audience. Founders, builders or industry operators are one named group among several. |
| 4 | Founders, builders or industry operators (people who run the work in that industry) are the main stated audience. |
| 5 | As 4, and the agenda has dedicated networking time or a small-group working format. |

## 3. Easy to get to

Score travel, cost and admission separately, then take the lowest of the three. Travel is measured from the home city. The cost bands are example figures in dollars: scale them if the person's currency is on a very different scale.

| Score | Travel | Ticket cost | Admission |
|---|---|---|---|
| 5 | In the home city or its region | Free | Open registration |
| 4 | Up to 1 hour drive | Under 50 | |
| 3 | 1 to 2 hour drive | 50 to 250 | Host approval or application |
| 2 | Over 2 hours drive, no flight | 250 to 500 | |
| 1 | Flight or overnight stay | Over 500 | Invite only or closed group |

## 4. New or emerging topic

Evidence: the event's main subject and industry.

| Score | Subject |
|---|---|
| 1 | General business, career or legal basics with no specific technology or industry problem. |
| 2 | General startup or product topics found at most startup events. |
| 3 | A mainstream technology topic widely covered for two years or more, or a mix of industries with no single focus. |
| 4 | One specific industry with little software presence (farming, construction, utilities, public services), or a specialised technical niche. |
| 5 | A frontier topic that has been in practical use for about a year or less, or technology applied to a low-software industry as the event's main subject. |

## 5. Backing and crowd

Evidence: who the organizer is, published attendance for this or a past edition, and named investors, sponsors or co-hosts.

| Score | What the page shows |
|---|---|
| 1 | The organizer cannot be identified, or speakers or founders pay to appear, and there is no attendance figure or named backer. |
| 2 | An identifiable organizer, but no attendance figure and no named investors, sponsors or co-hosts. |
| 3 | An established organizer (university, industry association, innovation hub, or a community group with past seasons), with attendance and backers unpublished. |
| 4 | An established organizer, plus either published attendance of 50 or more or named investors, sponsors or co-hosts. |
| 5 | An established organizer, published attendance of 200 or more, and named investors, sponsors or co-hosts. |

## Rules

1. **Source.** Score from the organizer's own page. If only a listing site has the event, score from it and say so in the reason.
2. **Missing information.** If the page has no evidence for a criterion, use last year's edition and write "from <year>" in the reason. If there is no past edition either, score that criterion 3 and mark it with an asterisk as unconfirmed.
3. **Reason and source.** Every event gets one line that names the evidence behind its highest-weight scores, with a link to the page it came from.
4. **Date.** An event with no published date for the month cannot be the pick. List it as "watch" and recheck it.
5. **Tie-break.** Equal totals are ordered by higher Problems score, then Room, then New, then Access, then fewer unconfirmed scores.
6. **Event details.** Every suggested event lists its organizer, expected attendance, investors and sponsors, and venue. Where a figure is not published, give last year's and label it, or say it is not published.
7. **Events that need a flight.** They are ranked with every other event and can be the pick. They score 1 on Access, which is the only edge closer events get: do not add another travel limit. Mark each event as drive or fly, and give a rough travel note for the fly ones.
8. **Regular series.** A series in the log that has not posted its date for the month yet is listed as "expected". While a series whose last edition scored higher than the pick is still expected, the pick is provisional.
9. **Unconfirmed dates.** Some event platforms' pages load without a date. Confirm such a date on a second page, or mark the date unconfirmed.

## Worked examples

These two events are made up, to show the arithmetic.

**A local AI builders demo night: 27.**
Problems 5: the page asks for "working projects rather than slide decks". Room 5: aimed at people building tools, with a food and networking break. Access 5: in the home city (5), free (5), open registration (5), lowest is 5. New 3: the night's theme is a mainstream AI topic. Backing 4: named hosts, a named sponsor and 94 people at a past edition. Total 2 x 5 + 5 + 5 + 3 + 4 = 27.

**A one-day agent summit in the nearest big city: 23.**
Problems 3: three panels plus demos, so talks are most of the agenda. Room 4: researchers, developers, founders and investors are the stated audience, with no networking block listed. Access 3: a 1 to 2 hour drive (3), price not stated so 3 unconfirmed, host approval (3), lowest is 3. New 5: agent memory and multi-agent orchestration. Backing 5: a university host, a venture firm as co-host and 431 people the year before. Total 2 x 3 + 4 + 3 + 5 + 5 = 23.
