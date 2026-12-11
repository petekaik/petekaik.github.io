# LinkedIn draft: spotify-curator, open music data and style playlists

Merges the two spotify-curator stories (portfolio issues #32 and #34) into one post, as Pete asked on 10 Dec 2026.
Sources: spotify-curator PR #26 (squash `ca00378`, Last.fm replaced) and PR #28 (squash `9ea485b`, genres from
MusicBrainz, style playlists). The 6 Dec zero-playlist run is in spotify-curator issue #23.

**Hold until** the Sun 13 Dec 09:00 weekly gift has built the mood and style playlists on the deployed code, with
"rock" dropped as a style (Pete, 10 Dec: too broad). The post says the fix works, so it needs that run.
No date or campaign figures are quoted. Typefully's trial ends around 12 Dec, so Pete pastes this into LinkedIn.

Revised 11 Dec 2026: Pete added the corporate angle (switching a provider or integration used to be a sizeable
effort; AI acceleration already changes that). "Under twelve hours" = spotify-curator #23 opened 2026-12-08 10:21 UTC,
PR #26 merged 21:54 UTC. First line takes QA's nit from PR #35 ("surfaced", since nobody knows when Spotify dropped genres).

## Suggested Tue 15 Dec 08:30 Helsinki, English

Two vendor changes surfaced in my weekly playlist curator in one week. Last.fm moved its API behind a paid plan, so the 6 December run built zero playlists. Spotify had stopped returning artist genres, which I only found by measuring the live profile. Moving discovery to open music data (ListenBrainz, MusicBrainz, Deezer) took under twelve hours from issue to merged code. Local models wrote most of it, and review gates checked it before it shipped. In my career, switching a service provider or rebuilding an integration has been a sizeable project of its own. AI acceleration is already shrinking that cost, and that changes how much vendor lock-in should weigh when you choose a platform.

#AgenticAI #Guardrails
