# petekaik.github.io

Source of the portfolio at **[gitpages.morgeweb.com](https://gitpages.morgeweb.com/)**: Petteri Kaikkonen, agile delivery and quality leader who builds working systems with AI agents. The positioning is one line: *I make AI-enabled delivery auditable.*

The site is plain static HTML on GitHub Pages. No framework, no build step, no cookies.

## What is here

| Path | What it is |
|---|---|
| `index.html` | The main page: experience, selected work, and every public repository |
| `home-video/` | Case page: a home video pipeline across five repositories, where measurements shaped the design |
| `rainer/` | Case page: gated autonomy, a dev loop where an agent writes the fix and plain code decides whether it ships |
| `viikkoraha/` | Live build of the [viikkoraha-react](https://github.com/petekaik/viikkoraha-react) family allowance PWA |
| `BRAND.md` | Voice and claim rules for everything public |

## How it stays honest

Every number on a case page links to the line in a public repository where it was measured, or is labelled as not published. Three workflows keep the site from drifting:

- **Sync projects** (daily): regenerates the project sections of `index.html` from the GitHub API. A project gets a Live link only if its page actually answers.
- **Check links** (every PR, every push, daily): every link and asset on the published pages must resolve, and every *Selected work* repository must have a presentable README and a landing page of its own.
- **Campaign metrics** (daily during a campaign): collects GitHub traffic and [GoatCounter](https://petekaik.goatcounter.com/) visits into the `campaign-metrics` branch.

Changes arrive as pull requests and a human merges them.

## Run the checks locally

```bash
python3 .github/scripts/sync_projects.py --selftest
python3 .github/scripts/check_links.py --selftest
GITHUB_TOKEN=$(gh auth token) python3 .github/scripts/check_links.py --featured
```

Standard-library Python 3 only.
