#!/usr/bin/env python3
"""Collect campaign metrics into a CSV, and render the results page from it.

  campaign_metrics.py collect DATA.csv           # daily, from the workflow
  campaign_metrics.py report DATA.csv OUT.html   # once, at the end of the campaign
  campaign_metrics.py --selftest

DATA.csv rows: date,source,metric,value. A later row for the same (date, source, metric)
replaces the earlier one, so re-running a day is safe.
Env (collect): GITHUB_TOKEN (public stats), METRICS_GH_TOKEN (repo traffic, needs
Administration: read on all repos), GOATCOUNTER_TOKEN + GOATCOUNTER_CODE (site visits),
LI_DATE / LI_PROFILE_VIEWS_7D / LI_SEARCH_7D / LI_FOLLOWERS / LI_IMPRESSIONS_7D (typed in by hand).
Stdlib only. Missing tokens skip that source; they never fail the run.
"""
import csv
import datetime as dt
import html
import json
import re
import os
import pathlib
import sys
import time
import urllib.parse
import urllib.error
import urllib.request

USER = os.environ.get("GH_USER", "petekaik")
START, END = dt.date(2026, 11, 30), dt.date(2026, 12, 11)
LINKEDIN = {  # env var -> metric name
    "LI_PROFILE_VIEWS_7D": "profile_views_7d",
    "LI_SEARCH_7D": "search_appearances_7d",
    "LI_FOLLOWERS": "followers",
    "LI_IMPRESSIONS_7D": "post_impressions_7d",
}


def get(url, token=None):
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "campaign-metrics"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        # GoatCounter errors are HTML pages full of CSS: keep the title, heading and message text only
        parts = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m)).strip()
                 for m in re.findall(r"<(?:title|h1|p)[^>]*>(.*?)</(?:title|h1|p)>", body, re.S)]
        msg = " | ".join(p for p in parts if p)[:300] or body[:200]
        raise RuntimeError(f"{e.code} {url}: {msg}") from None


def load(path):
    p = pathlib.Path(path)
    if not p.exists():
        return {}
    with p.open(newline="") as f:
        return {(r["date"], r["source"], r["metric"]): int(r["value"]) for r in csv.DictReader(f)}


def save(path, data):
    with pathlib.Path(path).open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "source", "metric", "value"])
        for (d, s, m), v in sorted(data.items()):
            w.writerow([d, s, m, v])


def github(today):
    tok = os.environ.get("GITHUB_TOKEN")
    rows = {}
    rows[(today, "github", "followers")] = get(f"https://api.github.com/users/{USER}", tok)["followers"]
    repos = [r for r in get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner", tok) if not r["fork"]]
    rows[(today, "github", "stars")] = sum(r["stargazers_count"] for r in repos)
    if traffic := os.environ.get("METRICS_GH_TOKEN"):
        for r in repos:  # GitHub keeps only 14 days of traffic: this daily snapshot is the history
            try:
                views = get(f"https://api.github.com/repos/{USER}/{r['name']}/traffic/views", traffic)["views"]
            except Exception as e:
                print(f"traffic {r['name']}: {e}", file=sys.stderr)
                continue
            for v in views:
                d = v["timestamp"][:10]
                rows[(d, "github", f"views:{r['name']}")] = v["count"]
                rows[(d, "github", f"uniques:{r['name']}")] = v["uniques"]
    return rows


def site(today):
    tok, code = os.environ.get("GOATCOUNTER_TOKEN"), os.environ.get("GOATCOUNTER_CODE")
    if not (tok and code):
        return {}
    base = f"https://{code}.goatcounter.com/api/v0/stats"
    first = dt.date.fromisoformat(today) - dt.timedelta(days=13)
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")  # end may not be in the future
    q = urllib.parse.urlencode({"start": f"{first}T00:00:00Z", "end": now})
    rows = {(s["day"][:10], "site", "visitors"): s["daily"] for s in get(f"{base}/total?{q}", tok)["stats"]}
    for i in range(14):
        d = first + dt.timedelta(days=i)
        q = urllib.parse.urlencode({"start": f"{d}T00:00:00Z", "end": min(f"{d}T23:59:59Z", now), "limit": 20})
        for s in get(f"{base}/toprefs?{q}", tok)["stats"]:
            rows[(str(d), "site", f"ref:{s['name'] or '(direct)'}")] = s["count"]
        time.sleep(0.3)  # API limit is 4 requests a second
    return rows


def linkedin(today):
    d = os.environ.get("LI_DATE") or today
    dt.date.fromisoformat(d)  # reject anything that is not a date
    return {(d, "linkedin", m): int(os.environ[k]) for k, m in LINKEDIN.items() if os.environ.get(k, "").strip()}


def collect(path):
    today = str(dt.datetime.now(dt.timezone.utc).date())
    data = load(path)
    for source in (github, site, linkedin):
        try:
            data.update(source(today))
        except Exception as e:  # one broken source must not lose the others' numbers
            print(f"{source.__name__}: {e}", file=sys.stderr)
    save(path, data)


# ---------- report ----------

def series(data, source, prefix):
    out = {}
    for (d, s, m), v in data.items():
        if s == source and m.startswith(prefix) and START <= dt.date.fromisoformat(d) <= END:
            out.setdefault(m, {})[d] = v
    return out


def first_last(points):
    days = sorted(points)
    return (points[days[0]], days[0], points[days[-1]], days[-1]) if days else None


def fmt(n):
    return f"{n:,}".replace(",", " ")


def table(head, rows):
    th = "".join(f"<th scope=col>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>"


def change_rows(data, source, labels):
    rows = []
    for metric, label in labels.items():
        fl = first_last(series(data, source, metric).get(metric, {}))
        if not fl:
            rows.append((label, "no data", "", "", ""))
            continue
        a, da, b, db = fl
        delta = b - a
        rows.append((label, f"{fmt(a)} <small>{da}</small>", f"{fmt(b)} <small>{db}</small>",
                     f"{'+' if delta >= 0 else '−'}{fmt(abs(delta))}", f"{delta / a:+.0%}" if a else ""))
    return rows


def report(path, out):
    data = load(path)
    days = [str(START + dt.timedelta(days=i)) for i in range((END - START).days + 1)]
    visitors = series(data, "site", "visitors").get("visitors", {})
    refs = {m[4:]: sum(p.values()) for m, p in series(data, "site", "ref:").items()}
    views = series(data, "github", "views:")
    repo_tot = {m[6:]: sum(p.values()) for m, p in views.items()}
    gh_daily = {d: sum(p.get(d, 0) for p in views.values()) for d in days}
    li_refs = sum(v for k, v in refs.items() if "linkedin" in k.lower() or "lnkd.in" in k.lower())
    peak = max([*visitors.values(), *gh_daily.values(), 1])

    def bar(n):
        return f'<span class=bar style="--w:{n / peak:.3f}"></span>{fmt(n)}'

    daily = table(["Day", "Portfolio visitors", "Repo views"],
                  [(d, bar(visitors.get(d, 0)), bar(gh_daily[d])) for d in days])
    top = lambda d: sorted(d.items(), key=lambda kv: -kv[1])[:5]
    body = f"""
<h2>LinkedIn <small>typed in by hand from LinkedIn's own analytics: it has no API for personal profiles</small></h2>
{table(["Metric", "Start", "End", "Change", "%"], change_rows(data, "linkedin", {
    "profile_views_7d": "Profile views, last 7 days", "search_appearances_7d": "Search appearances, last 7 days",
    "followers": "Followers", "post_impressions_7d": "Post impressions, last 7 days"}))}
<p class=note>The start reading is from 30 Nov, the first day of posting, so the impressions row does not compare two full weeks.
LinkedIn's daily export shows 4 378 impressions in the first week and 2 343 in the second
(<a href="https://github.com/{USER}/{USER}.github.io/blob/master/campaign/2026-12-analysis.md">analysis</a>).</p>
<h2>Portfolio site <small>GoatCounter, no cookies</small></h2>
<p class=kpis><b>{fmt(sum(visitors.values()))}</b> visitors in the campaign · <b>{fmt(li_refs)}</b> came from LinkedIn</p>
{table(["Top referrers", "Visits"], [(html.escape(k), fmt(v)) for k, v in top(refs)]) if refs else "<p>No referrer data.</p>"}
<h2>GitHub <small>traffic API, snapshotted daily because GitHub keeps only 14 days</small></h2>
<p class=kpis><b>{fmt(sum(repo_tot.values()))}</b> repository views in the campaign</p>
{table(["Metric", "Start", "End", "Change", "%"], change_rows(data, "github", {"followers": "Followers", "stars": "Stars, all repos"}))}
{table(["Most viewed repos", "Views"], [(html.escape(k), fmt(v)) for k, v in top(repo_tot)]) if repo_tot else ""}
<h2>Day by day</h2>
{daily}"""
    page = f"""<!doctype html>
<html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Campaign results, {START:%-d %b} – {END:%-d %b %Y} · Petteri Kaikkonen</title>
<meta name=description content="Measured results of a two-week LinkedIn campaign, generated from a CSV anyone can check.">
<style>
:root {{ color-scheme: light dark; --paper: light-dark(oklch(96.5% .014 85), oklch(18% .028 258));
  --ink: light-dark(oklch(22% .05 262), oklch(94% .012 85)); --muted: light-dark(oklch(43% .04 262), oklch(76% .03 255));
  --rule: light-dark(oklch(82% .022 85), oklch(34% .03 258)); --bar: light-dark(oklch(40% .09 195), oklch(74% .1 190)); }}
body {{ margin: 0 auto; max-width: 46rem; padding: 2rem 1rem 4rem; background: var(--paper); color: var(--ink);
  font: 1rem/1.5 "IBM Plex Sans", "Helvetica Neue", Arial, sans-serif; }}
h1 {{ font-size: 1.8rem; line-height: 1.2; }} h2 {{ margin-top: 2.5rem; font-size: 1.2rem; }}
small, .note {{ color: var(--muted); font-weight: normal; font-size: .85em; }}
table {{ width: 100%; border-collapse: collapse; font-variant-numeric: tabular-nums; margin: .75rem 0; }}
th, td {{ text-align: left; padding: .35rem .5rem; border-bottom: 1px solid var(--rule); }}
th {{ font-size: .8rem; text-transform: uppercase; letter-spacing: .05em; color: var(--muted); }}
.bar {{ display: inline-block; height: .6rem; width: calc(var(--w) * 8rem); background: var(--bar); margin-right: .4rem; }}
.kpis b {{ font-size: 1.4rem; }} a {{ color: inherit; }}
</style>
<script data-goatcounter="https://{os.environ.get('GOATCOUNTER_CODE', USER)}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head><body>
<p><a href="/">← Portfolio</a></p>
<h1>Two-week campaign: what moved</h1>
<p class=note>{START:%-d %b} – {END:%-d %b %Y}. Every number below comes from <a href="https://github.com/{USER}/{USER}.github.io/blob/campaign-metrics/daily.csv">daily.csv</a>,
written by a <a href="https://github.com/{USER}/{USER}.github.io/blob/master/.github/workflows/campaign-metrics.yml">daily GitHub Action</a>.
The page is generated from that file by <code>campaign_metrics.py report</code>. Days with no data show as zero.</p>
{body}
</body></html>
"""
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out).write_text(page)


def selftest():
    import tempfile
    tmp = pathlib.Path(tempfile.mkdtemp())
    csvp = tmp / "d.csv"
    save(csvp, {("2026-11-30", "linkedin", "profile_views_7d"): 40, ("2026-12-11", "linkedin", "profile_views_7d"): 90,
                ("2026-12-01", "site", "visitors"): 5, ("2026-12-02", "site", "visitors"): 7,
                ("2026-12-01", "site", "ref:linkedin.com"): 4, ("2026-12-01", "site", "ref:(direct)"): 1,
                ("2026-12-01", "github", "views:spotify-curator"): 10, ("2026-11-01", "github", "views:spotify-curator"): 999,
                ("2026-11-30", "github", "followers"): 3, ("2026-12-11", "github", "followers"): 4})
    data = load(csvp)
    data[("2026-12-02", "site", "visitors")] = 8  # re-run of a day replaces, not adds
    save(csvp, data)
    assert len(load(csvp)) == 10
    os.environ.update(LI_DATE="2026-11-30", LI_FOLLOWERS="120")
    assert linkedin("2026-12-05") == {("2026-11-30", "linkedin", "followers"): 120}
    os.environ["LI_FOLLOWERS"] = "12; rm -rf /"
    try:
        linkedin("2026-12-05")
        raise AssertionError("non-numeric input accepted")
    except ValueError:
        pass
    del os.environ["LI_FOLLOWERS"], os.environ["LI_DATE"]
    report(csvp, tmp / "out.html")
    page = (tmp / "out.html").read_text()
    assert "<b>13</b> visitors" in page and "<b>4</b> came from LinkedIn" in page, "site totals"
    assert "<b>10</b> repository views" in page, "views outside the window must not count"
    assert "+50" in page and "+125%" in page, "linkedin change"
    assert "no data" in page  # search appearances never entered
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif sys.argv[1:2] == ["collect"]:
        collect(sys.argv[2])
    elif sys.argv[1:2] == ["report"]:
        report(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
