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
- **Corrected by the reconfirmation below:** this section first called the "night" result the most reliable finding. It is not; it flips between older and newer searches.

## Why this title, beyond the numbers

1. **It's true in every word.** The report was classified SECRET NOFORN in 1968, and has since been declassified and approved for public release. The capitals echo its stamp. "What it says really happened" is what the video does.
2. **It keeps Udorn and 1968** for the base's veterans, who search for it by name. YouTube's top suggestion for "udorn" is "udorn air base thailand".
3. **It keeps Video 4's promise.** Video 4 ends: "from the Air Force's own report". This title is that report.
4. **It's original.** Searching the old and new phrasings found no video on this night. The "What … Really …" shape is common, as in "What R. Lee Ermey Really Did in Vietnam (Real Records)" (25K views a day), but this title copies none.
5. **It leaves the place to the thumbnail.** "Thailand" isn't in the title, so the thumbnail and the first line of the description say it ("Udorn Royal Thai Air Force Base, Thailand").

## Reconfirmation (29 December 2026, same day)

Tool: `production/video5/tools/title_reconfirm_v5.py`. Result: `research/data/video5_title_reconfirm_result.json`.

The backtest had two weak points, and this pass tests both.

**1. Channel size.** Each video's views per day were divided by its own channel's median, so a word only counts if it does better than that channel usually does.
- Sample: 372 videos from 26 channels with 5 or more videos in the data.
- Effects shrink a lot once channel size is removed:

| Word | Videos | Typical score with it (1.0 = the channel's usual) |
|---|---|---|
| "Really" | 11 | 1.81× |
| "Worst" / "most" | 26 | 1.60× |
| "1968" | 33 | 1.16× |
| "Air Force" | 33 | 1.07× |
| A word in capitals | 60 | 1.07× |
| "Secret" / "hidden" / "never" | 58 | 1.06× |
| "What …" | 36 | 0.92× |
| "Night" | 18 | 0.90× |

**2. Holding up on new data.** Each word was measured separately on the older searches (16–22 December, 807 videos) and the newer ones (28–29 December, 206 videos).
- **The same in both:** "secret / hidden / never", capitals, and "worst / most". Those are the dependable findings.
- **"Night" flips:** it did slightly better than average in the older searches and worse in the newer ones, where the copied "night sappers" titles sit. So its penalty is not reliable, and the earlier claim that it was the most reliable finding is withdrawn.
- **"Air Force", "What …", "1968" and a place first also flip.** Read them as noise.

**Scores on the within-channel results:**

| Title | Score |
|---|---|
| What the Air Force's SECRET Report Says Really Happened at Udorn in 1968 (Real Records) | **+0.14** |
| The Air Force's SECRET Report on the Night Its Base in Thailand Was Attacked (Real Records) | +0.03 |
| Udorn 1968: The Night Sappers Got Inside an American Air Base in Thailand (Real Records) | +0.02 |
| The First Attack on an American Air Base in Thailand, Hour by Hour (Real Records) | 0.00 |

**Uniqueness:** a YouTube search for the exact title and for "air force secret report vietnam" found no video like it (`research/data/demand_2026-12-29_video5_title2.json`).

**Verdict:**
- The new title is still the best of the four on every check.
- Its real advantage is smaller than the first backtest said, and rests on the parts that held up: "SECRET" in capitals, and "Really".
- The old title was not as bad as −0.81 suggested.
- Title wording is a small lever here; the thumbnail and the first 30 seconds matter more.

## Thumbnail

`production/VIDEO5_THUMBNAIL_A.jpg` (tool `production/video5/tools/thumbnail_v5.py`)
- **The picture:** an airman working on the Udorn flight line at night, from the Air Force's own film shot at Udorn in August 1967 (National Archives, USAF-48947). It's labelled "U.S. AIR FORCE FILM · UDORN, THAILAND, 1967".
- **The words:** "22:25", the minute the attack began, and "UDORN, 1968", with a red "SECRET" mark that echoes the report's classification. The mark is our lettering, not part of the film.
- **Sharpness:** the frame is used at its native pixels with no enlargement, so it is as sharp as the 1967 film scan allows. That is softer than the HD Tuy Hoa scan used for Video 4, because this is 16mm film shot at night.
- **The time label:** the words sit on the left and clear of YouTube's time label at the home-page and "Up next" sizes.

## Thumbnail check (30 December 2026): B replaces A

Files: A (`production/video5/tools/thumbnail_v5.py`), B and C (`production/video5/tools/thumbnail_v5b.py`).

**The three versions:**
- **A:** the night airman, "22:25", "UDORN, 1968", and a "SECRET" stamp that is our own lettering.
- **B:** the same airman, the report's own "SECRET NOFORN" stamp (struck through when it was declassified), and the typed line "attacked Udorn RTAFB at 2225 hours" in a red box, from PDF page 32. The words are "THEY GOT INSIDE."
- **C:** the same as B, with the words "2225 HOURS".

**What I checked:**
1. **The winners.** The 20 fastest-growing Vietnam-era videos in the saved search data, at most two per channel, ranging from 9,000 to 20,000 views a day:
   - Almost all are bright, with big faces and 2–4 big words.
   - Only 1 in 20 has a mean brightness under 60.
   - One is in our own style: "HIS REAL RECORD" (Saluting Distance), a real document crop with a red box beside a face.
2. **Brightness** (0 = black, 255 = white):

| Thumbnail | Mean brightness |
|---|---|
| A | 62 |
| B | 110 |
| C | 109 |
| Winners' median | 115 |

3. **A simulated feed.** A, B and C placed among six winners at home-page size (360 px) and sidebar size (168 px), with a time label on each.

**Result:**
- **B is the strongest.**
  - "THEY GOT INSIDE." reads at both sizes and adds something the title doesn't: the title is about the report, the thumbnail is about the event.
  - The real typed line with the red box says "real record" at a glance. That is the channel's promise, and the same pattern as the winning "HIS REAL RECORD".
  - It is close to the winners' brightness.
- **A is the darkest,** and its words repeat the title ("SECRET", "Udorn 1968").
- **C has a weaker hook,** since a time means little to someone who doesn't know the story.
- **Accuracy:** "THEY GOT INSIDE." matches both reports. The 1973 report says the unit "successfully penetrated the defensive perimeter… reached and damaged some USAF aircraft", and the 1968 report puts the attackers within grenade range of the C-141. It is non-graphic.
- **Limits:**
  - This is a visual check plus one measurement, not a click-through test.
  - The struck stamp is a black smudge at sidebar size.
  - The airman is from the 1967 film and is labelled so.
- **After upload:** if click-through at 48 hours is clearly below the channel's other videos, swap to A and compare.

## Bright version check (30 December 2026)

The question was why we don't use a bright thumbnail like the winners. Tool: `production/video5/tools/thumbnail_v5d.py`.

**Why the winners are bright:** almost all of the 20 are AI-generated daylight pictures, which our rules don't allow, and the attack itself was at night.

**Bright versions from real daylight film** (the 1967 Udorn film):
- **D:** an RF-4C on the Udorn ramp in a revetment, with a marshaller waving it in. It has a black top bar reading "THEY GOT INSIDE." and the same report line in a red box. Brightness 137.
- **E:** the pilot with his ground crew. Rejected: the faces are blurred and cut off.

**Feed test of A, B and D:**
- **D:** the brightest of ours, and its words read best at sidebar size. But it has no face, and the jet is soft and hazy.
- **B:** brightness 110, close to the winners' median of 115, so it is already about as bright as they are. It keeps a face.

**Faces among the 20 winners:** about 14 show a clear face. Two show only an object (a tomahawk, an F-111).

**Decision:**
- **B is the main thumbnail.** It is bright enough, and it has the face.
- **D is the backup.** Swap to it if B's click-through at 48 hours is clearly below the channel's other videos.
- **Limit:** this is not click data.

## B, revised (30 December 2026): a readable SECRET

**The problem:** the owner pointed out that the "SECRET NOFORN" on B read as a black smudge.
- Every classification marking on all 66 pages of the report was struck through by hand when it was declassified, so no clean stamp exists.

**The fix:**
- B now uses the single word "SECRET" from the foot of PDF page 63, the marking with the lightest strike.
- Only the scan's contrast was raised (levels 15–55), so the printed letters read through the strike.
- The strike still shows as a grey band, so the record stays honest about having been declassified. Nothing is redrawn.
- The word reads at home-page size. At sidebar size it is small but legible.

**Owner's decision (30 December 2026):** keep the original struck "SECRET NOFORN" from page 32. The page-63 version is withdrawn, and B is back to the version before the revision.
