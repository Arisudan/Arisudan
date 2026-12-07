#!/usr/bin/env python3
"""Builds a snake-and-ladder board and activity stats from real GitHub data."""
import datetime as dt
import json
import math
import os
import urllib.request

USER = os.environ.get("USERNAME", "Arisudan")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
DAYS = 100
IST = dt.timedelta(hours=5, minutes=30)
CELL, BX, BY = 54, 30, 100
LEVELS = ["#161B22", "#0E4429", "#006D32", "#26A641", "#39D353"]
GOLD, INK, MUTED = "#FFC857", "#F0F6FC", "#9DA7B3"
EVENT_TYPES = {"PushEvent", "PullRequestEvent", "IssuesEvent", "IssueCommentEvent",
               "PullRequestReviewEvent", "CreateEvent"}


def api(url, body=None):
    headers = {"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json",
               "User-Agent": "snake-ladder"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def get_days():
    q = ("query($l:String!){user(login:$l){contributionsCollection{contributionCalendar"
         "{weeks{contributionDays{date contributionCount}}}}}}")
    d = api("https://api.github.com/graphql",
            json.dumps({"query": q, "variables": {"l": USER}}).encode())
    weeks = d["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    days = sorted((x["date"], x["contributionCount"]) for w in weeks
                  for x in w["contributionDays"] if x["date"] <= today)[-DAYS:]
    while len(days) < DAYS:
        first = dt.date.fromisoformat(days[0][0]) - dt.timedelta(days=1)
        days.insert(0, (first.isoformat(), 0))
    return days


def get_hours():
    hrs = [0] * 24
    try:
        for page in (1, 2, 3):
            events = api(f"https://api.github.com/users/{USER}/events/public?per_page=100&page={page}")
            if not events:
                break
            for e in events:
                if e.get("type") in EVENT_TYPES:
                    t = dt.datetime.strptime(e["created_at"], "%Y-%m-%dT%H:%M:%SZ") + IST
                    hrs[t.hour] += 1
    except Exception as ex:  # events are optional
        print("events unavailable:", ex)
    return hrs


def center(n):
    i = n - 1
    r, c = divmod(i, 10)
    if r % 2 == 1:
        c = 9 - c
    return BX + c * CELL + CELL / 2, BY + (9 - r) * CELL + CELL / 2


def runs(cnt, active):
    out, s = [], None
    for i, v in enumerate(cnt + [None]):
        on = v is not None and ((v > 0) == active)
        if on and s is None:
            s = i
        if not on and s is not None:
            out.append((s, i - 1))
            s = None
    return out


def level(v, mx):
    if v == 0:
        return 0
    r = v / mx
    return 1 if r <= .25 else 2 if r <= .5 else 3 if r <= .75 else 4


def hour_label(h):
    return f"{h % 12 or 12} {'AM' if h < 12 else 'PM'}"


def snake_path(t, h):
    dx, dy = h[0] - t[0], h[1] - t[1]
    L = math.hypot(dx, dy) or 1
    amp = min(30, L / 4)
    nx, ny = -dy / L, dx / L
    c1 = (t[0] + dx / 3 + nx * amp, t[1] + dy / 3 + ny * amp)
    c2 = (t[0] + 2 * dx / 3 - nx * amp, t[1] + 2 * dy / 3 - ny * amp)
    return (f"M{t[0]:.1f} {t[1]:.1f}C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} "
            f"{h[0]:.1f} {h[1]:.1f}")


BOARD_CSS = """<style>
.t{font:800 30px 'Segoe UI',Arial,sans-serif;fill:#F0F6FC;letter-spacing:3px}
.sub{font:400 13px 'Segoe UI',Arial,sans-serif;fill:#9DA7B3}
.num{font:400 10px Consolas,monospace;fill:#8B949E}
.cnt{font:700 20px 'Segoe UI',Arial,sans-serif;fill:#F0F6FC;text-anchor:middle}
.tag{font:700 9px Consolas,monospace;fill:#FFC857;letter-spacing:1px}
.lg{font:400 12px 'Segoe UI',Arial,sans-serif;fill:#9DA7B3}
.scale{fill:none;stroke:#FF9B9B;stroke-width:3;stroke-linecap:round;stroke-dasharray:2 9;animation:slither 1.2s linear infinite}
.today{fill:none;stroke:#FFC857;stroke-width:3;animation:blink 1.6s ease-in-out infinite}
@keyframes slither{to{stroke-dashoffset:-22}}
@keyframes blink{50%{opacity:.25}}
</style>"""


def build_board(days):
    dates = [d for d, _ in days]
    cnt = [c for _, c in days]
    mx = max(max(cnt), 1)
    ladders = sorted([r for r in runs(cnt, True) if r[1] - r[0] >= 2], key=lambda r: -(r[1] - r[0]))[:5]
    snakes = sorted([r for r in runs(cnt, False) if r[1] - r[0] >= 3], key=lambda r: -(r[1] - r[0]))[:4]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 700" width="600" height="700" role="img" '
         f'aria-label="Snake and ladder board of the last {DAYS} days of GitHub activity: '
         f'{sum(cnt)} contributions, {sum(1 for c in cnt if c)} active days">', BOARD_CSS,
         '<rect width="600" height="700" rx="18" fill="#0D1117"/>',
         '<rect x=".75" y=".75" width="598.5" height="698.5" rx="17.5" fill="none" stroke="#243456" stroke-width="1.5"/>',
         '<text class="t" x="30" y="52">SNAKES &amp; LADDERS</text>',
         f'<text class="sub" x="30" y="78">My last {DAYS} days on GitHub · {dates[0]} to {dates[-1]} · '
         f'numbers show contributions</text>',
         f'<rect x="{BX - 6}" y="{BY - 6}" width="{CELL * 10 + 12}" height="{CELL * 10 + 12}" rx="12" '
         f'fill="#0D1117" stroke="#30363D" stroke-width="1.5"/>']
    for n in range(1, DAYS + 1):
        cx, cy = center(n)
        x, y = cx - CELL / 2, cy - CELL / 2
        v = cnt[n - 1]
        o.append(f'<rect x="{x + 1:.1f}" y="{y + 1:.1f}" width="{CELL - 2}" height="{CELL - 2}" rx="6" '
                 f'fill="{LEVELS[level(v, mx)]}"/>')
    for a, b in ladders:
        (x0, y0), (x1, y1) = center(a + 1), center(b + 1)
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1
        ux, uy, nx, ny = dx / L, dy / L, -dy / L, dx / L
        g = ['<g stroke="#FFC857" stroke-linecap="round" opacity=".9">']
        for s in (-6, 6):
            g.append(f'<line x1="{x0 + nx * s:.1f}" y1="{y0 + ny * s:.1f}" x2="{x1 + nx * s:.1f}" '
                     f'y2="{y1 + ny * s:.1f}" stroke-width="3"/>')
        for k in range(1, int(L // 16) + 1):
            px, py = x0 + ux * k * 16, y0 + uy * k * 16
            g.append(f'<line x1="{px - nx * 6:.1f}" y1="{py - ny * 6:.1f}" x2="{px + nx * 6:.1f}" '
                     f'y2="{py + ny * 6:.1f}" stroke-width="2.5"/>')
        g.append('</g>')
        o.append("".join(g))
    for a, b in snakes:
        t, h = center(a + 1), center(b + 1)
        d = snake_path(t, h)
        o.append(f'<g opacity=".92"><path d="{d}" fill="none" stroke="#B8333F" stroke-width="9" '
                 f'stroke-linecap="round"/><path class="scale" d="{d}"/>'
                 f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="8" fill="#B8333F" stroke="#0D1117" stroke-width="2"/>'
                 f'<circle cx="{h[0] - 3:.1f}" cy="{h[1] - 2:.1f}" r="1.8" fill="#fff"/>'
                 f'<circle cx="{h[0] + 3:.1f}" cy="{h[1] - 2:.1f}" r="1.8" fill="#fff"/></g>')
    for n in range(1, DAYS + 1):
        cx, cy = center(n)
        x, y = cx - CELL / 2, cy - CELL / 2
        v = cnt[n - 1]
        o.append(f'<text class="num" x="{x + 5:.1f}" y="{y + 13:.1f}">{n}</text>')
        if v:
            o.append(f'<text class="cnt" x="{cx:.1f}" y="{cy + 9:.1f}">{v}</text>')
    sx, sy = center(1)
    ex, ey = center(DAYS)
    o.append(f'<text class="tag" x="{sx - CELL / 2 + 5:.1f}" y="{sy + 22:.1f}">START</text>')
    o.append(f'<text class="tag" x="{ex - CELL / 2 + 5:.1f}" y="{ey + 22:.1f}">TODAY</text>')
    o.append(f'<rect class="today" x="{ex - CELL / 2 + 1:.1f}" y="{ey - CELL / 2 + 1:.1f}" '
             f'width="{CELL - 2}" height="{CELL - 2}" rx="6"/>')
    trail = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in (center(n) for n in range(1, DAYS + 1)))
    o.append(f'<path d="{trail}" fill="none" stroke="{GOLD}" stroke-opacity=".12" stroke-width="3"/>')
    o.append(f'<path d="{trail}" pathLength="100" fill="none" stroke="{GOLD}" stroke-width="9" '
             f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="7 93" stroke-dashoffset="7">'
             f'<animate attributeName="stroke-dashoffset" from="7" to="-93" dur="18s" repeatCount="indefinite"/></path>')
    o.append(f'<g><animateMotion dur="18s" repeatCount="indefinite" path="{trail}"/>'
             f'<circle r="9" fill="{GOLD}" stroke="#0D1117" stroke-width="2"/>'
             f'<circle cx="-3" cy="-2" r="2" fill="#0D1117"/><circle cx="3" cy="-2" r="2" fill="#0D1117"/></g>')
    ly = 676
    o.append(f'<text class="lg" x="30" y="{ly}">Less</text>')
    for i, c in enumerate(LEVELS):
        o.append(f'<rect x="{60 + i * 17}" y="{ly - 11}" width="13" height="13" rx="3" fill="{c}"/>')
    o.append(f'<text class="lg" x="150" y="{ly}">More</text>')
    o.append(f'<g stroke="{GOLD}" stroke-width="2" stroke-linecap="round"><line x1="204" y1="{ly - 12}" x2="204" y2="{ly + 2}"/>'
             f'<line x1="212" y1="{ly - 12}" x2="212" y2="{ly + 2}"/><line x1="204" y1="{ly - 8}" x2="212" y2="{ly - 8}"/>'
             f'<line x1="204" y1="{ly - 2}" x2="212" y2="{ly - 2}"/></g>')
    o.append(f'<text class="lg" x="220" y="{ly}">streak</text>')
    o.append(f'<path d="M270 {ly - 2}q6-12 12 0t12 0" fill="none" stroke="#B8333F" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<text class="lg" x="302" y="{ly}">idle gap</text>')
    o.append(f'<circle cx="372" cy="{ly - 5}" r="5" fill="{GOLD}"/>')
    o.append(f'<text class="lg" x="383" y="{ly}">walks the days in order</text>')
    o.append('</svg>')
    return "\n".join(o)


STATS_CSS = """<style>
.l{font:700 11px Consolas,monospace;fill:#9DA7B3;letter-spacing:1.5px}
.v{font:800 28px 'Segoe UI',Arial,sans-serif;fill:#FFC857}
.h{font:700 12px Consolas,monospace;fill:#FFC857;letter-spacing:2px}
.x{font:600 13px 'Segoe UI',Arial,sans-serif;fill:#F0F6FC;text-anchor:middle}
.m{font:400 11px 'Segoe UI',Arial,sans-serif;fill:#9DA7B3;text-anchor:middle}
.n{font:400 12px 'Segoe UI',Arial,sans-serif;fill:#9DA7B3}
.b{transform-box:fill-box;transform-origin:50% 100%;animation:grow .9s ease both}
@keyframes grow{from{transform:scaleY(0)}}
</style>"""


def build_stats(days, hours):
    dates = [d for d, _ in days]
    cnt = [c for _, c in days]
    idx = len(cnt) - 1 if cnt[-1] else len(cnt) - 2
    cur = 0
    while idx >= 0 and cnt[idx]:
        cur += 1
        idx -= 1
    longest = max([b - a + 1 for a, b in runs(cnt, True)] or [0])
    tiles = [("TODAY", cnt[-1]), ("LAST 7 DAYS", sum(cnt[-7:])), ("CURRENT STREAK", f"{cur}d"),
             ("LONGEST STREAK", f"{longest}d"), ("ACTIVE DAYS", f"{sum(1 for c in cnt if c)}/{DAYS}"),
             ("BEST DAY", max(cnt))]
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 530" width="600" height="530" role="img" '
         'aria-label="GitHub activity: daily contributions for the last 7 days and the hours of the day when I am most active">',
         STATS_CSS, '<rect width="600" height="530" rx="18" fill="#0D1117"/>',
         '<rect x=".75" y=".75" width="598.5" height="528.5" rx="17.5" fill="none" stroke="#243456" stroke-width="1.5"/>']
    for i, (lab, val) in enumerate(tiles):
        x, y = 30 + (i % 3) * 182, 20 + (i // 3) * 68
        o.append(f'<rect x="{x}" y="{y}" width="176" height="62" rx="10" fill="#161B22" stroke="#30363D" stroke-width="1.5"/>')
        o.append(f'<text class="l" x="{x + 14}" y="{y + 22}">{lab}</text>')
        o.append(f'<text class="v" x="{x + 14}" y="{y + 52}">{val}</text>')
    o.append('<text class="h" x="30" y="190">LAST 7 DAYS · CONTRIBUTIONS PER DAY</text>')
    last = cnt[-7:]
    m7 = max(max(last), 1)
    step = 540 / 7
    for k, c in enumerate(last):
        h = max(70 * c / m7, 3)
        x = 30 + k * step + (step - 44) / 2
        fill = GOLD if c else "#30363D"
        o.append(f'<rect class="b" style="animation-delay:{k * .1:.1f}s" x="{x:.1f}" y="{280 - h:.1f}" width="44" '
                 f'height="{h:.1f}" rx="6" fill="{fill}"/>')
        o.append(f'<text class="x" x="{x + 22:.1f}" y="{280 - h - 7:.1f}">{c}</text>')
        day = dt.date.fromisoformat(dates[len(dates) - 7 + k]).strftime("%a")
        o.append(f'<text class="m" x="{x + 22:.1f}" y="300">{day}</text>')
    o.append('<text class="h" x="30" y="345">WHEN I CODE · HOURS OF THE DAY (IST)</text>')
    mh = max(max(hours), 1)
    peak = hours.index(max(hours))
    for h in range(24):
        v = hours[h]
        bh = max(80 * v / mh, 2)
        x = 30 + h * 22.5 + 3
        fill = "#30363D" if not v else GOLD
        op = 1 if (not v or h == peak) else round(.35 + .5 * v / mh, 2)
        o.append(f'<rect class="b" style="animation-delay:{h * .03:.2f}s" x="{x:.1f}" y="{440 - bh:.1f}" '
                 f'width="16" height="{bh:.1f}" rx="4" fill="{fill}" opacity="{op}"/>')
    for h, lab in ((0, "12a"), (6, "6a"), (12, "12p"), (18, "6p"), (23, "11p")):
        o.append(f'<text class="m" x="{30 + h * 22.5 + 11:.1f}" y="460">{lab}</text>')
    if sum(hours):
        o.append(f'<text class="x" x="300" y="487">Most active around {hour_label(peak)} IST</text>')
    else:
        o.append('<text class="x" x="300" y="487">No recent public activity found</text>')
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    o.append(f'<text class="m" x="300" y="512">Updated {stamp} UTC · GitHub tracks activity, not time spent</text>')
    o.append('</svg>')
    return "\n".join(o)


def main():
    days = get_days()
    hours = get_hours()
    os.makedirs("assets", exist_ok=True)
    with open("assets/snake-ladder.svg", "w", encoding="utf-8") as f:
        f.write(build_board(days))
    with open("assets/activity-stats.svg", "w", encoding="utf-8") as f:
        f.write(build_stats(days, hours))
    print("written", sum(c for _, c in days), "contributions over", DAYS, "days")


if __name__ == "__main__":
    main()
