#!/usr/bin/env python3
"""Fail if any link or asset on the published pages is broken.

Checks every href/src in tracked *.html outside drafts/. Relative links and links to this
site must exist as files in the repo, or else answer 200 over the network (other repos'
project pages share the domain). External links must answer below 400.
--featured: every Selected work repo has a presentable README and its own landing page.
--repo: README shape, no em dashes in index.html, and no home network address, email address
or secret in tracked text (use 192.0.2.x / example.com; mark a deliberate line with check-allow).
CHECK_ROOT=<dir> checks another repo. Stdlib only. Run:  python3 .github/scripts/check_links.py [--selftest]
"""
import os
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(os.environ.get("CHECK_ROOT") or pathlib.Path(__file__).resolve().parents[2]).resolve()
CNAME = (ROOT / "CNAME").read_text().strip() if (ROOT / "CNAME").exists() else ""
SITE_BASE = os.environ.get("SITE_BASE", "")  # e.g. https://gitpages.morgeweb.com/<repo>/ when checking another repo
LINK = re.compile(r'(?:href|src)="([^"]+)"')
SKIP = ("mailto:", "tel:", "javascript:", "data:", "#", "https://www.linkedin.com/")  # LinkedIn answers bots with 429/999; profile URL is checked by hand


def local_target(page, url):
    """Repo path a link points to, or None if it is not on this site."""
    u = urllib.parse.urlsplit(url)
    if u.scheme and u.netloc != CNAME:
        return None
    path = u.path if u.scheme or url.startswith("/") else (page.parent / u.path).relative_to(ROOT).as_posix()
    p = ROOT / urllib.parse.unquote(path).lstrip("/")
    return p / "index.html" if p.is_dir() or path.endswith("/") else p


GH_FILE = re.compile(r"https://github\.com/([^/]+)/([^/]+)/(?:blob|tree)/([^/?#]+)/?([^?#]*)")


def status(url):
    if (m := GH_FILE.match(url)) and os.environ.get("GITHUB_TOKEN"):
        # GitHub's HTML pages answer bursts with 503; the API is authenticated and steady
        owner, repo, ref, path = m.groups()
        url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}?ref={ref}"
    for attempt in range(3):
        req = urllib.request.Request(url, headers={"User-Agent": "portfolio-linkcheck"})
        if url.startswith("https://api.github.com/"):
            req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504):
                return e.code
            code = e.code
        except (urllib.error.URLError, TimeoutError) as e:
            code = str(e)
        time.sleep(3 * (attempt + 1))
    return code  # ponytail: still-flaky after 3 tries counts as broken; daily rerun shows if it was transient


def check(url, page):
    if url.startswith(SKIP):
        return None
    url = url.split("#")[0]
    if url.startswith("//"):
        url = "https:" + url
    u = urllib.parse.urlsplit(url)
    if u.scheme and not u.path.strip("/") and u.netloc != CNAME:
        return None  # bare origin, e.g. <link rel="preconnect">: nothing to fetch
    target = local_target(page, url)
    if target is not None and target.exists():
        return None
    if target is not None and not url.startswith("http"):
        if not SITE_BASE:
            return "missing file"  # relative link to a file that is not in the repo
        # another repo's Pages site: ../ and /x resolve against the shared domain, so ask it
        url = urllib.parse.urljoin(SITE_BASE + page.relative_to(ROOT).as_posix(), url)
    s = status(url if url.startswith("http") else f"https://{CNAME}{url}")
    return None if isinstance(s, int) and s < 400 else f"HTTP {s}"


def pages():
    out = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    files = [f for f in out.split() if not f.startswith("drafts/")]
    if SITE_BASE:
        files = [f for f in files if f == "index.html"]  # another repo: Pages serves its landing page; app HTML is served elsewhere
    return [ROOT / f for f in files]


def featured():
    """Every Selected work repo needs a presentable README and a landing page that answers."""
    import base64, json, os
    sys.path.insert(0, str(ROOT / ".github/scripts"))
    import sync_projects as sp
    hdr = {"Accept": "application/vnd.github+json", "User-Agent": "portfolio-linkcheck"}
    if tok := os.environ.get("GITHUB_TOKEN"):
        hdr["Authorization"] = f"Bearer {tok}"
    base, bad = sp.site_base(), []
    for name in sp.FEATURED:
        api = f"https://api.github.com/repos/{sp.USER}/{name}"
        try:
            with urllib.request.urlopen(urllib.request.Request(api, headers=hdr), timeout=20) as r:
                repo = json.load(r)
            with urllib.request.urlopen(urllib.request.Request(api + "/readme", headers=hdr), timeout=20) as r:
                readme = base64.b64decode(json.load(r)["content"]).decode()
        except urllib.error.HTTPError as e:
            bad.append(f"{name}: GitHub API {e.code} (repo or README missing)")
            continue
        bad += [f"{name}: README {p}" for p in readme_problems(readme)]
        live = sp.live_url(repo, base)
        if not live or live.rstrip("/") == base:
            bad.append(f"{name}: no landing page of its own (got {live})")
    return bad


def readme_problems(text):
    lines = [l for l in text.splitlines() if l.strip()]
    out = []
    if not lines or not lines[0].startswith("# "):
        out.append("must start with a '# Title' line")
    if len(lines) < 15:
        out.append(f"too thin ({len(lines)} non-empty lines, want 15+)")
    if "\u2014" in text:
        out.append(f"has {text.count(chr(0x2014))} em dashes")
    return out


PRIVATE = [
    (re.compile(r"\b(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b|\bf[cd][0-9a-f]{2}:[0-9a-f]{1,4}:[0-9a-f:]*", re.I), "home network address"),
    (re.compile(r"\b(?!git@|noreply@)[A-Za-z0-9._%+-]+@(?!example\.|users\.noreply\.)[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.(?:com|net|org|fi|io|dev|me|co|eu|info)\b"), "email address"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}|\bsk-[A-Za-z0-9-]{20,}|\bAIza[0-9A-Za-z_-]{35}"), "secret"),
]
TEXT = (".md", ".html", ".txt", ".yml", ".yaml", ".json", ".toml", ".py", ".js", ".sh", ".css", ".cfg", ".ini", ".env")


def repo_problems():
    """Checks for a portfolio repo: README shape, no em dashes on its pages, nothing private in tracked text."""
    out = []
    readme = ROOT / "README.md"
    out += [f"README.md: {p}" for p in readme_problems(readme.read_text() if readme.exists() else "")]
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    for f in files:
        path = ROOT / f
        if f.startswith("drafts/") or not f.endswith(TEXT) or not path.is_file():
            continue
        text = path.read_text(errors="ignore")
        if any(len(l) > 5000 for l in text.splitlines()):
            continue  # minified build output: browser keys ship there by design
        if f == "index.html" and "\u2014" in text:
            out.append(f"{f}: {text.count(chr(0x2014))} em dashes")
        for n, line in enumerate(text.splitlines(), 1):
            for rx, what in PRIVATE:
                m = rx.search(line)
                if m and what == "secret" and "abcdefghij" in m.group(0):
                    continue  # obvious test fixture
                if m and not line.lstrip().startswith(("#!", "<!--")) and "check-allow" not in line:
                    out.append(f"{f}:{n}: {what} ({m.group(0)[:24]})")
    return out


def main():
    seen, bad = {}, []
    for page in pages():
        for url in set(LINK.findall(page.read_text())):
            key = (url if url.startswith("http") else (page.parent.as_posix(), url))
            if key not in seen:
                seen[key] = check(url, page)
            if seen[key]:
                bad.append(f"{page.relative_to(ROOT)}: {url} -> {seen[key]}")
    print(f"{len(seen)} links checked")
    if "--repo" in sys.argv:
        bad += [f"repo {b}" for b in repo_problems()]
    if "--featured" in sys.argv:
        bad += [f"featured {b}" for b in featured()]
    for b in bad:
        print("BROKEN", b)
    sys.exit(1 if bad else 0)


def selftest():
    idx = ROOT / "index.html"
    assert check("#top", idx) is None
    assert check("mailto:x@example.com", idx) is None
    assert check("home-video/", idx) is None
    assert check("no-such-dir/", idx) == "missing file"
    assert local_target(idx, f"https://{CNAME}/rainer/") == ROOT / "rainer" / "index.html"
    assert local_target(idx, "https://github.com/x") is None
    assert check("https://fonts.gstatic.com", idx) is None
    assert readme_problems("# T\n" + "x\n" * 20) == []
    assert len(readme_problems("## How\n" + "x\n" * 3 + "a \u2014 b")) == 3
    assert PRIVATE[0][0].search("cam at 192.168.1.131") and not PRIVATE[0][0].search("doc 192.0.2.11")  # check-allow secretscan:ignore
    assert PRIVATE[0][0].search("prefix fd12:3456:789a::/64") and not PRIVATE[0][0].search("doc 2001:db8::1")  # check-allow secretscan:ignore
    assert PRIVATE[1][0].search("mail me@gmail.com") and not PRIVATE[1][0].search("x@users.noreply.github.com")  # check-allow secretscan:ignore
    assert PRIVATE[2][0].search("ghp_" + "a" * 30)
    assert GH_FILE.match("https://github.com/o/r/blob/abc/docs/x.md?plain=1#L3").groups() == ("o", "r", "abc", "docs/x.md")
    print("selftest ok")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
