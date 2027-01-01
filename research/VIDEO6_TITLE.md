# Video 6: title, locked after a reconfirmation (1 January 2027)

**The Vietnam Sentry Dogs You've NEVER Heard Of, and What They Really Did (Real Records)**

(86 characters.)

## Why it replaced the first pick

The first pick was "What Air Force Sentry Dogs Really Did in Vietnam and Thailand (Real Records)". The reconfirmation found it carried none of the words that have held up in the data.

**1. What held up in Video 5's stricter checks** (`research/VIDEO5_TITLE.md`): across all the saved Vietnam-era searches, within each channel, and in both the older and the newer searches:
- "secret / hidden / never"
- a word in capitals
- "worst / most"

"Air Force" and "What…" flipped between the two halves, so they count as noise.

**2. The dog videos themselves** (`research/data/demand_2027-01-01_video6.json`): 30 dog videos, 5 minutes or longer, under 3 years old. Median views per day:

| Title has… | With | Without |
|---|---|---|
| "never / secret / forgotten" (9 videos) | 25 | 5 |
| A word in capitals (6) | 20 | 6 |
| "handler" (12) | 18 | 5 |
| "What / Why" (4) | 9 | 9 |

- The three fastest-growing dog videos all use "Never". At 388, 356 and 298 views a day, they are far ahead of the rest.
- **Limit:** 30 videos is a small sample, and channel size is not removed here. It agrees with point 1, which did remove it.

**3. Scores** (Video 5's within-channel results; "held up" counts the words from point 1):

| Title | Characters | Score | Held-up words |
|---|---|---|---|
| **The Vietnam Sentry Dogs You've NEVER Heard Of, and What They Really Did (Real Records)** | **86** | **+0.16** | **2** |
| What Air Force Sentry Dogs Really Did in Vietnam and Thailand (Real Records) | 76 | +0.19 | 0 |
| Told to Hold Their Breath: What Air Force Sentry DOGS Really Did in Vietnam (Real Records) | 90 | +0.25 | 1 (over the limit) |
| The Air Force Sentry Dogs You've NEVER Heard Of: What They Really Did in Vietnam (Real Records) | 95 | +0.14 | 2 (over the limit) |

The within-channel scores are close enough to be noise. The held-up words and the dog-video pattern decide it.

**4. Unique:** a YouTube search for the exact title, and for "vietnam sentry dogs you've never heard of", found nothing like it (`research/data/demand_2027-01-01_video6_title.json`).
- It is not a copy. One competitor ends "(You've Never Heard Of Them)", about an Army tracker unit.

## What it gives up, and how that is covered

- **"Air Force" and "Thailand"** leave the title, to fit under 90 characters. The thumbnail carries "AIR FORCE · THAILAND", and the description names both in its first line.
- **"Vietnam"** is where the searches are. The Thai bases were part of the Vietnam War.

## Honesty check

- **"You've never heard of":** a fair claim to a general viewer. Almost every dog video is about Army scout dogs, and the search found no video on the Air Force's sentry dogs.
- **"What they really did":** the video tells it only from the two records (the 1973 Thailand report and the Air Force's official base-defense history).

## Thumbnail

**Use B: `production/VIDEO6_THUMBNAIL_B.jpg`** (tool `production/video6/tools/thumbnail_v6.py`). Backup: A.

- **The picture:** a handler in his helmet with his German Shepherd, from the Air Force's training film "Air Force Veterinary Support for Military Dog Program in SEA" (TF 6195, 1968; DoD PIN 27893), filmed in South Vietnam.
  - The label reads "U.S. AIR FORCE FILM · SENTRY DOG, 1968".
- **The words:**
  - "IT SAW THEM FIRST."
  - The report's own line, "…sentry dog first alerted defense personnel of an enemy presence", cut from "Base Defense in Thailand", PDF p. 47, in a red box.
  - The pill "AIR FORCE · THAILAND" carries the two words the title gave up.
- **Accuracy:** in the three attacks after Udorn whose first alert the records describe, a dog found the attackers first (`research/VIDEO6_FACTS.md`).
- **Sharpness:** the film survives only at 640×480, so the frame is enlarged just 1.5 times. It is as sharp as the source allows. Nothing is drawn or generated.
- **The time label:** the words clear it at the home-page and sidebar sizes.
- **Backup A:** the same words over an alert dog looking up, from 0:44 of the same film. It is darker, with a smaller face.
