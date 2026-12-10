# LinkedIn draft: spotify-curator, open music data and style playlists

Merges the two spotify-curator stories (portfolio issues #32 and #34) into one post, as Pete asked on 10 Dec 2026.
Sources: spotify-curator PR #26 (squash `ca00378`, Last.fm replaced) and PR #28 (squash `9ea485b`, genres from
MusicBrainz, style playlists). The 6 Dec zero-playlist run is in spotify-curator issue #23.

**Hold until** the Sun 13 Dec 09:00 weekly gift has built the mood and style playlists on the deployed code, with
"rock" dropped as a style (Pete, 10 Dec: too broad). The post says the fix works, so it needs that run.
No date or campaign figures are quoted. Typefully's trial ends around 12 Dec, so Pete pastes this into LinkedIn.

## Suggested Tue 15 Dec 08:30 Helsinki, English

Two vendor changes hit my weekly playlist curator in one week. On 6 December it built zero playlists: Last.fm had moved its API behind a paid plan. Then I found Spotify no longer returns artist genres, so my taste profile held none and part of the ranking did nothing. The first one I spotted in an empty weekly gift. The second showed up only when I measured the live profile. Both fixes use open music data (ListenBrainz, MusicBrainz, Deezer), and real genres made room for three weekly playlists in the styles I actually play. Local models wrote most of the code. If you build on someone else's API, measure what your system produces, because the vendor won't tell you.

#AgenticAI #Guardrails
