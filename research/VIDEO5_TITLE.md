# Video 5: title — locked after the backtest (29 December 2026)

**What the Air Force's SECRET Report Says Really Happened at Udorn in 1968 (Real Records)**

87 characters. One sentence, no "Documentary", no "|". It replaces the earlier "Udorn 1968: The Night Sappers Got Inside an American Air Base in Thailand (Real Records)", which the backtest below does not support.

## The backtest

Tool: `production/video5/tools/title_backtest_v5.py`. Result: `research/data/video5_title_backtest_result.json`.

- **The sample:** every video in the channel's saved YouTube searches from 16–29 December 2026, including 8 new searches today for "night attack" titles (`research/data/demand_2026-12-29_video5_backtest.json`).
  - Kept: Vietnam-era military titles, 8 minutes or longer, published in the last two years.
  - That leaves **791 videos from 404 channels**. The median video gets 92 views a day.
- **The test:** for each title feature, the median views per day of videos whose titles have it against those whose titles don't.

| Title feature | Videos with it | Median views/day with | Without |
|---|---|---|---|
| "Night" | 62 | 24 | 103 |
| "Sapper(s)" | 31 | 10 | 110 |
| "Inside" / "got inside" | 27 | 91 | 93 |
| "Air base" | 9 | 19 | 93 |
| "Thailand" or a Thai base | 8 | 13 | 95 |
| A place or year first ("Udorn 1968:") | 123 | 104 | 91 |
| "Air Force" / "airmen" | 27 | 400 | 89 |
| "Secret" / "hidden" / "never" / "nobody" | 84 | 262 | 81 |
| A word in capitals ("SECRET") | 129 | 280 | 76 |
| "What …" | 87 | 154 | 89 |
| "Really" | 37 | 154 | 89 |
| "Worst" / "most" / "deadliest" | 68 | 371 | 82 |

- **"Night" + "sapper"/"inside" titles:** of 11 in the last two years, three did well:
  - 151K views in 2 months
  - 66K in 1 month
  - 35K in 2 months

  The other eight got 15 to 6,173 views, most of them from small channels telling the same Firebase Mary Ann story. The median is 7 views a day.
- **The mistake in the first check:** it cited only the three hits. That's survivorship bias; the backtest shows the pattern is crowded with copies that didn't work.

**Scoring the candidates** (average log ratio of the feature medians; features seen in fewer than 10 videos are left out):

| Title | Score |
|---|---|
| What the Air Force's SECRET Report Says Really Happened at Udorn in 1968 (Real Records) | **+0.79** |
| The Air Force's SECRET Report on the Night Its Base in Thailand Was Attacked (Real Records) (91 characters, over the limit) | +0.63 |
| Udorn 1968: The Night the War Reached the Air Force in Thailand (Real Records) | −0.03 |
| The First Attack on an American Air Base in Thailand, Hour by Hour (Real Records) | −0.19 |
| Udorn 1968: The Night Sappers Got Inside an American Air Base in Thailand (Real Records) (the earlier lock) | **−0.81** |

## Limits (honest)

- **Correlation, not cause.** Bigger channels may favour some words, like capitals and superlatives. The test can't separate the word from the channel using it.
- **Small samples.** "Air Force" has 27 videos and "Thailand" 8. Read those two as hints.
- **A topic-shaped sample.** It comes from searches about this channel's topics, not all of YouTube.
- **What is solid:** the negative result for "night" (62 videos) and "sapper" (31) is the most reliable finding, and it is what moved the title.

## Why this title, beyond the numbers

1. **It's true in every word.** The report was classified SECRET NOFORN in 1968, and has since been declassified and approved for public release. The capitals echo its stamp. "What it says really happened" is what the video does.
2. **It keeps Udorn and 1968** for the base's veterans, who search for it by name. YouTube's top suggestion for "udorn" is "udorn air base thailand".
3. **It keeps Video 4's promise.** Video 4 ends: "from the Air Force's own report". This title is that report.
4. **It's original.** Searching the old and new phrasings found no video on this night. The "What … Really …" shape is common, as in "What R. Lee Ermey Really Did in Vietnam (Real Records)" (25K views a day), but this title copies none.
5. **It leaves the place to the thumbnail.** "Thailand" isn't in the title, so the thumbnail and the first line of the description say it ("Udorn Royal Thai Air Force Base, Thailand").
