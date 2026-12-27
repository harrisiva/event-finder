#!/usr/bin/env python3
"""Build the monthly event pick email as HTML.

Usage:
  python3 render_email.py data.json > email.html

The HTML uses only tables and inline styles, so it holds up in Gmail on a phone.
Send the output as the email's HTML body. Do not edit the HTML by hand: change the
data file and run this again.

data.json:
{
  "month": "March 2027",
  "budget": 1500,                       # one all-in total per event
  "currency": "CAD",                    # the currency the budget and costs are in
  "regions": "local, Canada and the US",# optional, where the search looked
  "reply_url": "https://...",           # optional link to where the person answers
  "intro": "optional one line under the title",
  "sample": false,                      # true stamps SAMPLE DATA on the email
  "pick": { event } or null,
  "backups": [ { event }, ... ],        # zero, one or two
  "no_pick": {                          # used only when pick is null
    "looked_at": 31, "failed_relevance": 12, "over_budget": 7,
    "reason": "one or two plain sentences",
    "recheck": "Feb 23"
  },
  "expected": [ {"name": "...", "note": "...", "url": "..."} ],
  "watch":    [ {"name": "...", "note": "...", "url": "..."} ],
  "ruled_out":[ {"name": "...", "note": "...", "url": "..."} ]
}

event:
{
  "name": "...", "url": "https://...", "total": 27, "travel": "drive" or "fly",
  "provisional": "why, or empty", "when": "...", "venue": "...", "city": "...",
  "organizer": "...", "attendance": "...", "backers": "...",
  "cost_total": "$0", "cost_detail": "Free ticket + about $10 parking",
  "cost_estimate": false,
  "cost_chip": "optional short text for the cost chip, when there is no single total",
  "badge": "optional, e.g. ALREADY ACCEPTED",
  "why": "...", "meet": "...", "calendar": "...",
  "scores": {"problems": 5, "room": 5, "access": 5, "new": 3, "backing": 4}
}
"""
import html
import json
import sys

INK = "#1d1b2f"
PAPER = "#efe9dd"
CARD = "#fffdf8"
CORAL = "#ff5a36"
MUTED = "#6b6777"
LINE = "#d9d1c0"
MINT = "#1f8a70"
FONT = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;"
MONO = "font-family:'SF Mono',Menlo,Consolas,'Courier New',monospace;"

CRITERIA = [("problems", "Real problems (x2)"), ("room", "Builders in the room"),
            ("access", "Easy to get to"), ("new", "New topic"), ("backing", "Backing and crowd")]


def e(text):
    return html.escape(str(text if text is not None else ""))


def chip(text, bg, fg):
    # inline-block so chips wrap onto a second line on a narrow phone
    return (f'<span style="display:inline-block;background-color:{bg};color:{fg};{MONO}font-size:12px;font-weight:700;'
            f'letter-spacing:.06em;padding:6px 10px;border-radius:999px;white-space:nowrap;margin:0 6px 6px 0;">{text}</span>')


def travel_chip(ev):
    fly = ev.get("travel") == "fly"
    return chip(("&#9992;&#65039; FLY" if fly else "&#128663; DRIVE"), INK, "#ffffff")


def button(label, url, bg=CORAL, fg=INK):
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td bgcolor="{bg}" style="background-color:{bg};border-radius:8px;">'
            f'<a href="{e(url)}" style="display:inline-block;padding:13px 20px;{FONT}font-size:16px;font-weight:700;'
            f'color:{fg};text-decoration:none;">{label}</a></td></tr></table>')


def row(label, value, size=15):
    if not value:
        return ""
    return (f'<tr><td valign="top" style="padding:7px 10px 7px 0;{MONO}font-size:11px;letter-spacing:.08em;'
            f'text-transform:uppercase;color:{MUTED};width:92px;">{e(label)}</td>'
            f'<td valign="top" style="padding:6px 0;{FONT}font-size:{size}px;line-height:1.45;color:{INK};">{value}</td></tr>')


def score_bars(scores):
    out = ['<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">']
    for key, label in CRITERIA:
        val = int(scores.get(key, 0))
        cells = "".join(
            f'<td width="18" height="8" bgcolor="{CORAL if i < val else LINE}" '
            f'style="background-color:{CORAL if i < val else LINE};font-size:0;line-height:0;">&nbsp;</td>'
            f'<td width="3" style="font-size:0;line-height:0;">&nbsp;</td>' for i in range(5))
        out.append(
            f'<tr><td style="padding:4px 8px 4px 0;{FONT}font-size:13px;color:{INK};">{label}</td>'
            f'<td align="right" style="padding:4px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'{cells}<td style="padding-left:6px;{MONO}font-size:12px;color:{MUTED};">{val}/5</td></tr></table></td></tr>')
    out.append("</table>")
    return "".join(out)


def details(ev, size=15):
    cost = f'<b>{e(ev.get("cost_total"))}</b>'
    if ev.get("cost_estimate"):
        cost += f' <span style="color:{MUTED};">(estimate)</span>'
    if ev.get("cost_detail"):
        cost += f'<br><span style="color:{MUTED};font-size:{size - 2}px;">{e(ev["cost_detail"])}</span>'
    return ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">'
            + row("When", e(ev.get("when")), size)
            + row("Venue", e(ev.get("venue")), size)
            + row("Run by", e(ev.get("organizer")), size)
            + row("Crowd", e(ev.get("attendance")), size)
            + row("Backers", e(ev.get("backers")), size)
            + row("All-in", cost, size)
            + row("Why", e(ev.get("why")), size)
            + row("Meet", e(ev.get("meet")), size)
            + row("Calendar", e(ev.get("calendar")), size)
            + "</table>")


def pick_card(ev):
    cost_chip = ev.get("cost_chip") or (str(ev.get("cost_total")) + " ALL-IN" + (" (EST.)" if ev.get("cost_estimate") else ""))
    chips = travel_chip(ev) + chip(e(cost_chip), "#ffe9a8", INK)
    if ev.get("badge"):
        chips += chip(e(ev["badge"]), MINT, "#ffffff")
    if ev.get("provisional"):
        chips += chip("PROVISIONAL", CARD, INK).replace("border-radius:999px;", f"border-radius:999px;border:1px solid {INK};")
    prov = ""
    if ev.get("provisional"):
        prov = (f'<tr><td style="padding:0 20px 14px 20px;{FONT}font-size:13px;line-height:1.45;color:{MUTED};">'
                f'Provisional: {e(ev["provisional"])}</td></tr>')
    return f'''
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="{CARD}" style="background-color:{CARD};border:2px solid {INK};border-radius:14px;">
<tr><td style="padding:0;">
  <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>
    <td width="96" align="center" valign="middle" bgcolor="{CORAL}" style="background-color:{CORAL};border-radius:12px 0 0 0;padding:16px 6px;">
      <div style="{MONO}font-size:44px;font-weight:800;line-height:1;color:{INK};">{e(ev.get("total"))}</div>
      <div style="{MONO}font-size:12px;font-weight:700;letter-spacing:.1em;color:{INK};">OUT OF 30</div>
    </td>
    <td valign="middle" style="padding:14px 16px;">
      <div style="{MONO}font-size:11px;font-weight:700;letter-spacing:.14em;color:{CORAL};">THE PICK</div>
      <div style="{FONT}font-size:22px;font-weight:800;line-height:1.2;color:{INK};">{e(ev.get("name"))}</div>
      <div style="{FONT}font-size:14px;color:{MUTED};padding-top:3px;">{e(ev.get("city"))}</div>
    </td>
  </tr></table>
</td></tr>
<tr><td style="border-top:2px dashed {INK};font-size:0;line-height:0;">&nbsp;</td></tr>
<tr><td style="padding:14px 20px 4px 20px;">{chips}</td></tr>
{prov}
<tr><td style="padding:0 20px 8px 20px;">{details(ev)}</td></tr>
<tr><td style="padding:6px 20px 14px 20px;">
  <div style="{MONO}font-size:11px;letter-spacing:.08em;color:{MUTED};padding-bottom:4px;">HOW IT SCORED</div>
  {score_bars(ev.get("scores", {}))}
</td></tr>
<tr><td style="padding:4px 20px 20px 20px;">{button("See the event &rarr;", ev.get("url"), INK, "#ffffff")}</td></tr>
</table>'''


def backup_card(ev, n):
    est = " est." if ev.get("cost_estimate") else ""
    return f'''
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="{CARD}" style="background-color:{CARD};border:1px solid {LINE};border-radius:12px;">
<tr><td style="padding:14px 16px 4px 16px;">
  <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>
    <td valign="top">
      <div style="{MONO}font-size:11px;font-weight:700;letter-spacing:.14em;color:{MUTED};">BACKUP {n}</div>
      <div style="{FONT}font-size:17px;font-weight:800;line-height:1.25;color:{INK};"><a href="{e(ev.get("url"))}" style="color:{INK};text-decoration:underline;">{e(ev.get("name"))}</a></div>
      <div style="{FONT}font-size:13px;color:{MUTED};padding-top:2px;">{e(ev.get("city"))} &middot; {"fly" if ev.get("travel") == "fly" else "drive"} &middot; {e(ev.get("cost_total"))} all-in{est}</div>
    </td>
    <td width="58" align="right" valign="top">
      <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="{INK}" style="background-color:{INK};border-radius:8px;padding:7px 9px;{MONO}font-size:18px;font-weight:800;color:#ffffff;">{e(ev.get("total"))}<span style="font-size:11px;font-weight:400;">/30</span></td></tr></table>
    </td>
  </tr></table>
</td></tr>
<tr><td style="padding:2px 16px 12px 16px;">{details(ev, 13)}</td></tr>
</table>'''


def listing(title, items, note_color=MUTED):
    if not items:
        return ""
    rows = ""
    for it in items:
        name = e(it.get("name"))
        if it.get("url"):
            name = f'<a href="{e(it["url"])}" style="color:{INK};text-decoration:underline;">{name}</a>'
        rows += (f'<tr><td valign="top" style="padding:7px 0;border-top:1px solid {LINE};{FONT}font-size:14px;line-height:1.45;color:{INK};">'
                 f'<b>{name}</b><br><span style="color:{note_color};font-size:13px;">{e(it.get("note"))}</span></td></tr>')
    return (f'<tr><td style="padding:22px 20px 0 20px;"><div style="{MONO}font-size:12px;font-weight:700;letter-spacing:.14em;color:{INK};padding-bottom:6px;">{title}</div>'
            f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">{rows}</table></td></tr>')


def no_pick_card(d):
    np = d.get("no_pick", {})
    stats = ""
    for num, label in ((np.get("looked_at"), "looked at"), (np.get("failed_relevance"), "not your crowd"), (np.get("over_budget"), "over budget")):
        if num is None:
            continue
        stats += (f'<td align="center" width="33%" style="padding:10px 4px;"><div style="{MONO}font-size:28px;font-weight:800;color:{INK};line-height:1;">{e(num)}</div>'
                  f'<div style="{MONO}font-size:11px;letter-spacing:.06em;color:{MUTED};padding-top:4px;">{label.upper()}</div></td>')
    return f'''
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="{CARD}" style="background-color:{CARD};border:2px dashed {INK};border-radius:14px;">
<tr><td style="padding:20px 20px 6px 20px;">
  <div style="{MONO}font-size:11px;font-weight:700;letter-spacing:.14em;color:{CORAL};">THE PICK</div>
  <div style="{FONT}font-size:24px;font-weight:800;line-height:1.2;color:{INK};">Nothing cleared the bar.</div>
  <div style="{FONT}font-size:15px;line-height:1.5;color:{INK};padding-top:8px;">{e(np.get("reason"))}</div>
</td></tr>
<tr><td style="padding:6px 14px 6px 14px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>{stats}</tr></table></td></tr>
<tr><td style="padding:4px 20px 20px 20px;{FONT}font-size:14px;line-height:1.5;color:{MUTED};">Next look: <b style="color:{INK};">{e(np.get("recheck"))}</b>. You only get another email then if something makes the cut.</td></tr>
</table>'''


def render(d):
    month = e(d["month"])
    has_pick = bool(d.get("pick"))
    title = f"Your {month.split()[0]} pick" if has_pick else f"No {month.split()[0]} pick. Yet."
    default_intro = f"Budget: {d.get('budget', 0):,} {d.get('currency', '')} all-in.".replace("  ", " ")
    if d.get("regions"):
        default_intro = f"Ranked across {d['regions']}. " + default_intro
    intro = e(d.get("intro") or default_intro)
    sample = ""
    if d.get("sample"):
        sample = (f'<tr><td align="center" bgcolor="#ffe9a8" style="background-color:#ffe9a8;padding:8px;{MONO}font-size:12px;font-weight:700;'
                  f'letter-spacing:.1em;color:{INK};">SAMPLE DATA &middot; MADE-UP EVENTS &middot; NOT A REAL PICK</td></tr>')
    body = pick_card(d["pick"]) if has_pick else no_pick_card(d)
    backups = ""
    for i, ev in enumerate(d.get("backups") or [], 1):
        backups += f'<tr><td style="padding:12px 20px 0 20px;">{backup_card(ev, i)}</td></tr>'
    cta_title = "Going or not going?" if has_pick else "Got one in mind?"
    cta_text = ("Tell your agent. If you're going, it lands on your calendar with a reminder."
                if has_pick else "Tell your agent. Or change the budget, and it will look again.")
    cta_button = button("Answer &rarr;", d["reply_url"]) if d.get("reply_url") else ""
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark"><meta name="supported-color-schemes" content="light dark">
<title>{month} event picks</title></head>
<body style="margin:0;padding:0;background-color:{PAPER};">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="{PAPER}" style="background-color:{PAPER};"><tr><td align="center" style="padding:0;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="max-width:600px;">
{sample}
<tr><td bgcolor="{INK}" style="background-color:{INK};padding:26px 20px 24px 20px;">
  <div style="{MONO}font-size:12px;font-weight:700;letter-spacing:.18em;color:{CORAL};">EVENT PICK &middot; {month.upper()}</div>
  <div style="{FONT}font-size:32px;font-weight:800;line-height:1.15;color:#ffffff;padding-top:6px;">{title}</div>
  <div style="{FONT}font-size:14px;line-height:1.5;color:#cfcbe0;padding-top:8px;">{intro}</div>
</td></tr>
<tr><td style="padding:20px 20px 0 20px;">{body}</td></tr>
{backups}
{listing("ON DECK &middot; EXPECTED, NO DATE YET", d.get("expected"))}
{listing("ON WATCH &middot; MISSING SOMETHING", d.get("watch"))}
{listing("RULED OUT", d.get("ruled_out"))}
<tr><td style="padding:24px 20px 0 20px;">
  <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" bgcolor="{INK}" style="background-color:{INK};border-radius:14px;"><tr><td style="padding:20px;">
    <div style="{FONT}font-size:20px;font-weight:800;color:#ffffff;">{cta_title}</div>
    <div style="{FONT}font-size:14px;line-height:1.5;color:#cfcbe0;padding:6px 0 14px 0;">{cta_text}</div>
    {cta_button}
  </td></tr></table>
</td></tr>
<tr><td style="padding:18px 20px 30px 20px;{FONT}font-size:12px;line-height:1.5;color:{MUTED};">
  One pick a month at most. Every event is checked for builders in the room and for the budget before it is scored out of 30. Calendar clashes are named and never lower a score.
</td></tr>
</table></td></tr></table></body></html>'''


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1]) as fh:
        sys.stdout.write(render(json.load(fh)))
