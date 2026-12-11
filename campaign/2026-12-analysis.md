# LinkedIn campaign 30 Nov to 11 Dec 2026: what worked

PR team review, 11 Dec 2026, with Strategist, Herald and Skeptic lenses. The tuned post rules are in
BRAND.md under *LinkedIn posts*.

Sources: the LinkedIn analytics export for 28 Nov to 11 Dec (taken on the evening of 11 Dec), the post
texts in Typefully, and `daily.csv` on the `campaign-metrics` branch (site visits from GoatCounter).
Impressions are lifetime totals at export time, so a post from 11 Dec had hours and one from 30 Nov had
11 days.

## Headline

| Measure | Result |
|---|---|
| Posts | 15 in 10 working days, mostly the same idea in English and Finnish |
| Impressions | 6,721 (6,680 from campaign posts), 2,250 members reached |
| Engagements | 29 (0.43% of impressions) |
| New followers | 2 (772 at the end) |
| Week 1 vs week 2 impressions | 4,378 (28 Nov to 4 Dec) vs 2,343 (5 to 11 Dec), down 46% |
| Site visitors from LinkedIn | about 15, all on 1 to 3 Dec, all from the two posts with a link |

The account had been silent since 2019, so the first week carried a comeback effect. Week two had two
posts a day, most ideas shown twice to the same bilingual network, and December. The data can't separate
these causes.

## Posts

| # | Date | Lang | Type | Tags | Impr. | Eng. |
|---|---|---|---|---|---|---|
| 1 | Mon 30 Nov | FI | Personal humour (Claude refreshed my profile), image | none | 993 | 5 |
| 2 | Tue 1 Dec | EN | Profile launch, list, link, image | #AIDelivery #QualityEngineering #ClaudeCode | 534 | 4 |
| 3 | Wed 2 Dec | EN | Campaign measurement | #AIDelivery #Measurement | 854 | 1 |
| 4 | Wed 2 Dec | FI | Profile launch, list, link | #AIDelivery #QualityEngineering #ClaudeCode | 645 | 1 |
| 5 | Thu 3 Dec | EN | Experience: go/no-go evidence | #AIDelivery #QualityEngineering | 564 | 3 |
| 6 | Thu 3 Dec | FI | Campaign measurement | #AIDelivery #Measurement | 348 | 0 |
| 7 | Fri 4 Dec | EN | Project: music agent evaluation | #AIDelivery #Evaluation | 367 | 0 |
| 8 | Fri 4 Dec | FI | Experience: go/no-go evidence | #AIDelivery #QualityEngineering | 793 | 5 |
| 9 | Mon 7 Dec | EN | Experience: reconciliation and AI review | #AIDelivery #QualityEngineering | 157 | 6 |
| 10 | Mon 7 Dec | FI | Project: music agent evaluation | #AIDelivery #Evaluation | 356 | 1 |
| 11 | Tue 8 Dec | FI | Experience: reconciliation and AI review | #AIDelivery #QualityEngineering | 213 | 1 |
| 12 | Wed 9 Dec | EN | Campaign measurement, midpoint | #AIDelivery #Measurement | 147 | 0 |
| 13 | Wed 9 Dec | FI | Campaign measurement, midpoint | #AIDelivery #Measurement | 113 | 0 |
| 14 | Thu 10 Dec | EN | Agent autonomy: risk and value | #AIDelivery #Guardrails | 369 | 1 |
| 15 | Fri 11 Dec | FI | Agent autonomy: risk and value | #AIDelivery #Guardrails | 227 | 1 |

## By type

| Type | Posts | Impressions | Engagements | Rate |
|---|---|---|---|---|
| Experience opinion (#QualityEngineering) | 4 | 1,727 | 15 | 0.87% |
| Personal humour | 1 | 993 | 5 | 0.50% |
| Profile launch | 2 | 1,179 | 5 | 0.42% |
| Agent risk and value (#Guardrails) | 2 | 596 | 2 | 0.34% (0 to 1 days live) |
| Project evaluation (#Evaluation) | 2 | 723 | 1 | 0.14% |
| Campaign measurement (#Measurement) | 4 | 1,462 | 1 | 0.07% |

## What we can act on

1. **Experience posts get responses; posts about the posting don't.** Within week one, the go/no-go
   pair (1,357 impressions) drew 8 engagements and the first measurement pair (1,202) drew 1. Similar
   reach and timing, very different response. This is the clearest finding.
2. **More posts didn't buy more reach.** Doubling up in week two coincided with a 46% drop. We can't
   prove the cause, but nothing suggests volume helped.
3. **Neither language wins.** Across the seven EN/FI pairs, English got more impressions in four and
   Finnish in three (geometric mean ratio about 1.1). Going first gave no edge either. The second
   version mostly reached the same people again.
4. **Links are the only route to the site, and a weak one.** About 15 LinkedIn visitors, all from the
   two link posts, none after 3 Dec.
5. **Almost no conversion.** Two followers from 6,680 impressions. Reach isn't the bottleneck; giving
   the right people a reason to follow or talk is.

## What is noise (don't act on it)

- Post 9's 3.8% rate: 6 engagements on 157 impressions, while its Finnish twin got 1. Most likely a
  few people Pete knows. It supports finding 1 but shouldn't be copied as a formula.
- Question endings, image vs no image, 08:30 vs 12:00, weekday: each is one or two comparisons,
  tangled with week one and with language.
- Post 14 reaching 65% out-of-network (the Finnish posts we can see were 98% in-network) is one data
  point. Worth testing, not yet a rule. Its outside reach was mostly engineers abroad, not Finnish
  delivery leaders.

## Audience

Followers are 60% Helsinki region, mostly IT services, consulting and financial services; 44% senior,
14% director, 5% CXO. A quarter of them work at two large Finnish employers Pete has worked for. In
practice the posts mostly reached people who already know him.

## Tuning

Post rules: BRAND.md *LinkedIn posts*. In short: lead with experience posts, then agent risk/value
posts; project posts only with a delivery lesson; no posts about the posting after the results post;
two or three posts a week, one language per idea; links only when the click is the point; judge posts
by conversations, not impressions.

Experiments for the next two-week block (one change at a time):

1. **Language by week.** One week English only, the next Finnish only, three posts each. Compare
   impressions and engagements at the same post age.
2. **English #Guardrails reach.** Two English risk/value posts. Is the out-of-network share again well
   above the Finnish posts, and do profile views or followers follow?
3. **Opening line.** On experience posts, alternate a scene-first opener with a claim-first opener.

Measurement, kept light: every second Monday Pete downloads the LinkedIn analytics export (Analytics,
Export, last 14 days) and attaches it to the PR team's PR. The routine compares posts only at similar
age and reports per type. Followers and site visits keep coming from `daily.csv`.
