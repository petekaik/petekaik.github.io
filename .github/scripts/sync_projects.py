#!/usr/bin/env python3
"""Regenerate the project sections of index.html from the GitHub API.

Edits only the regions between <!-- sync:NAME --> and <!-- /sync:NAME --> markers.
Stdlib only. Run:  python3 .github/scripts/sync_projects.py [--selftest]
Env: GITHUB_TOKEN (optional, raises rate limit), GH_USER (default petekaik).
"""
import datetime as dt
import html
import json
import os
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
USER = os.environ.get("GH_USER", "petekaik")
SELF = f"{USER}.github.io"

# Curated by hand: the order here is the order on the page.
# Edit these blurbs to change the "Selected work" copy; everything else is automatic.
FEATURED = {
    "clairvoyant-optics": "Camera surveillance that never leaves the Mac. YOLOv8 finds people, ArcFace recognises family members, and macOS notifies you. Apple Silicon native, no cloud, no telemetry, 113+ tests.",
    "spotify-curator": "Finds small artists that fit your Spotify taste and builds a playlist per mood every week, from open music data: ListenBrainz, MusicBrainz and Deezer. An evaluation harness gates the ranking in CI; on a frozen candidate snapshot the top 15 picks have a median audience 5.56 times smaller than the pool.",
    "rainer-devloop": "A gated fix-and-ship loop for a personal agent system: a sandboxed coding agent writes each fix, and plain code tests, merges, deploys and rolls it back. Nine fixes shipped in its first three days, one rolled back by the loop, 85 tests in public CI.",
    "bounded-home-agents": "Two agents that run parts of a home inside limits set in code: a wall panel that ships one change a day through gates, a 24-hour canary and automatic rollback, and an operator agent that holds no token and can never touch a lock. Every rollback is on record, including a false alarm.",
    "sentinel": "Monitoring for a small home fleet where UNKNOWN is a first-class result, not a guess. Standard-library Python, one SQLite store, and a dashboard designed to be the fleet's only dead-man switch. After its analysis engine failed silently for 25 days, the monitor now watches itself: a check goes amber on one failed run and red on three.",
    "webos-webcam-viewer": "Live IP cameras on an LG TV, driven entirely by the remote. Plain ES5 because webOS 4 ships Chromium 53; motion alerts arrive from one HTTP request.",
    "pvr-cubox-fleet": "Two network-booted CuBox nodes that batch-deinterlace a DVB library on the i.MX6 hardware encoder, a design chosen from measurements, so Jellyfin can direct-play it forever after.",
    "multiroom-audio": "Turns a Raspberry Pi Zero W and a USB DAC into an AirPlay 2 and Spotify Connect speaker. Upstream players are built unmodified in CI under ARMv6 emulation and shipped as one signed apt package per device, canary first, promoted to stable after a soak.",
    "viikkoraha-react": "Weekly-allowance tracker for families: a React 19 PWA whose only database is the family's own Google Sheet. Installable, offline-friendly, no backend.",
}
# Live links for apps hosted somewhere other than the repo's own Pages/homepage (on this site or another repo's Pages).
LIVE = {"viikkoraha-react": "/viikkoraha/", "multiroom-audio": "/multiroom-audio-apt/"}  # multiroom-audio: its apt repo landing page
ARCHIVE_BEFORE = 2025  # repos last pushed before this year go into the collapsed archive


def fetch_repos():
    url = f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&sort=pushed"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "portfolio-sync"})
    if tok := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)  # ponytail: one page = 100 repos, paginate when you pass that


def site_base():
    cname = ROOT / "CNAME"
    return f"https://{cname.read_text().strip()}" if cname.exists() else f"https://{SELF}"


def answers(url):
    """True if the URL serves a page. Pages being on does not mean there is a page at the root."""
    req = urllib.request.Request(url, headers={"User-Agent": "portfolio-sync"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status < 400
    except Exception as e:
        print(f"no Live link, {url} does not answer: {e}", file=sys.stderr)
        return False


def live_url(r, base, check=answers):
    if r["name"] in LIVE:
        return base + LIVE[r["name"]]  # served from this repo; check_links.py covers it
    url = r.get("homepage") or (f"{base}/{r['name']}/" if r.get("has_pages") else None)
    return url if url and check(url) else None


def esc(s):
    return html.escape(s or "", quote=True)


def links(r, base):
    out = [f'<a href="{esc(r["html_url"])}">Code</a>']
    if live := live_url(r, base):
        out.append(f'<a href="{esc(live)}">Live</a>')
    return "".join(out)


def tags(r):
    t = ([r["language"]] if r.get("language") else []) + r.get("topics", [])[:3]
    return "".join(f"<li>{esc(x)}</li>" for x in t)


def render(repos, base, today=None):
    today = today or dt.date.today()
    repos = [r for r in repos if not r.get("fork") and not r.get("private") and r["name"] != SELF]
    by_name = {r["name"]: r for r in repos}
    year = lambda r, k: int(r[k][:4])

    featured = []
    for name, blurb in FEATURED.items():
        if r := by_name.get(name):
            featured.append(
                f'<article class="work" id="{esc(name)}">'
                f'<h3><a href="{esc(r["html_url"])}">{esc(name)}</a></h3>'
                f"<p>{esc(blurb)}</p>"
                f'<ul class="tags">{tags(r)}</ul>'
                f'<p class="links">{links(r, base)}</p></article>'
            )

    rest = [r for r in repos if r["name"] not in FEATURED]
    def row(r):
        return (
            f'<li><a href="{esc(r["html_url"])}">{esc(r["name"])}</a>'
            f'<span class="desc">{esc(r.get("description") or "No description yet.")}</span>'
            f'<span class="meta">{esc(r.get("language") or "")} <time datetime="{r["pushed_at"][:10]}">{year(r, "pushed_at")}</time></span></li>'
        )
    recent = [row(r) for r in rest if year(r, "pushed_at") >= ARCHIVE_BEFORE]
    archive = [row(r) for r in rest if year(r, "pushed_at") < ARCHIVE_BEFORE]
    index = (
        f'<ul class="repos">{"".join(recent)}</ul>'
        f'<details><summary>Archive: {len(archive)} earlier repositories, mostly containers, CI and Azure experiments from 2018 to 2024</summary>'
        f'<ul class="repos">{"".join(archive)}</ul></details>'
    )

    years = range(min(year(r, "created_at") for r in repos), today.year + 1)
    cols = []
    for y in years:
        ys = sorted((r for r in repos if year(r, "created_at") == y), key=lambda r: r["created_at"])
        dots = "".join(
            f'<a href="#{esc(r["name"])}" class="dot{" hot" if r["name"] in FEATURED else ""}" title="{esc(r["name"])}" aria-label="{esc(r["name"])}"></a>'
            if r["name"] in FEATURED else
            f'<a href="{esc(r["html_url"])}" class="dot" title="{esc(r["name"])}" aria-label="{esc(r["name"])}"></a>'
            for r in ys
        )
        cols.append(f'<li><span class="stack">{dots}</span><span class="yr">{y}</span></li>')
    timeline = f'<ol class="timeline" aria-label="Public repositories by year created">{"".join(cols)}</ol>'

    stamp = f'<time datetime="{today.isoformat()}">{today.strftime("%-d %B %Y")}</time>'
    return {"timeline": timeline, "featured": "".join(featured), "index": index, "count": str(len(repos)), "stamp": stamp}


def splice(doc, parts):
    for name, body in parts.items():
        pat = re.compile(rf"(<!-- sync:{name} -->).*?(<!-- /sync:{name} -->)", re.S)
        if not pat.search(doc):
            raise SystemExit(f"marker sync:{name} missing from index.html")
        doc = pat.sub(lambda m: m.group(1) + body + m.group(2), doc)
    return doc


def selftest():
    fake = [
        {"name": "sentinel", "html_url": "u1", "created_at": "2026-01-01", "pushed_at": "2026-02-01", "language": "Python", "topics": [], "has_pages": False},
        {"name": "old", "html_url": "u2", "created_at": "2018-01-01", "pushed_at": "2019-01-01", "language": None, "description": "<x>", "has_pages": True},
        {"name": "forked", "fork": True, "html_url": "u3", "created_at": "2020-01-01", "pushed_at": "2020-01-01"},
        {"name": SELF, "html_url": "u4", "created_at": "2018-01-01", "pushed_at": "2026-01-01"},
    ]
    p = render(fake, "https://x.test", dt.date(2026, 5, 1))
    assert p["count"] == "2", p["count"]
    assert 'id="sentinel"' in p["featured"] and "forked" not in str(p)
    assert "&lt;x&gt;" in p["index"] and "Archive: 1 " in p["index"]
    assert p["timeline"].count("<li>") == 9  # 2018..2026
    assert live_url(fake[1], "https://x.test", lambda u: True) == "https://x.test/old/"
    assert live_url(fake[1], "https://x.test", lambda u: False) is None
    assert splice("a<!-- sync:count -->9<!-- /sync:count -->b", {"count": "2"}) == "a<!-- sync:count -->2<!-- /sync:count -->b"
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        page = ROOT / "index.html"
        page.write_text(splice(page.read_text(), render(fetch_repos(), site_base())))
        print("index.html synced")
