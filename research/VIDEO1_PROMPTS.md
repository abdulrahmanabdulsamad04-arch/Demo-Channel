# Video 1: every prompt, from start to upload

This lists, in order, every prompt you typed to make Video 1, word for word, plus the prompts you pasted into other tools (the voice generator and the image editor). Short messages that only said "continue" after a pause are grouped. Between your prompts, the research, fact-checking, graphics and editing were done by me; this file says what each prompt produced and where the result is.

---

## Stage 1. The channel brief (4 December)

**Prompt:** you uploaded the channel brief from your earlier research.

- Saved as `research/CHANNEL_BRIEF.md`.
- **Result:** a re-check of the niche and of Video 1 (`research/CHECK_2026-12-04.md`).

**Then:** `continue` (7 December, twice, after usage-limit pauses) and `are you done?`

- **Result:** sourced facts for Video 1 (`research/VIDEO1_FACTS_2026-12-07.md`) and the outline (`research/VIDEO1_OUTLINE.md`).

---

## Stage 2. The title (8 December)

**Prompt:**
```
do a deep research and find the best video 1 title

you know my goal and when i want to be monitized

So it should be something people want to watch and something that is able to gather enough views, subscribers and watch time
```

**Then:**
```
reconfirm it
```
(You allowed me to read YouTube search pages to re-check it.)

- **Result:** the title "Parris Island vs. San Diego in 1966: Which Marine Boot Camp Was Really Harder?" with two test titles (`research/VIDEO1_TITLE.md`).

---

## Stage 3. The script (8 December)

**Prompt:**
```
Now, using the finalized title and everything we established during our research, write a powerful, high-retention YouTube script for a 13–15-minute video (approximately 1,900–2,200 words).
Study the storytelling techniques, pacing, emotional triggers, and retention strategies of the top-performing channels in this niche, and apply their strongest elements without copying their content.
The script must:

* Open with an irresistible hook within the first 10–15 seconds.
* Immediately deliver on the promise of the title and thumbnail.
* Build curiosity, emotional investment, and anticipation throughout.
* Use natural storytelling, seamless transitions, open loops, and strategic re-hooks.
* Maintain strong pacing without filler, repetition, or unnecessary explanations.
* Sound authentically human, compelling, and conversational—not AI-generated.
* Deliver a powerful, satisfying payoff that rewards viewers for watching until the end.
* End with a natural, compelling call to action.

Every sentence must serve a purpose. Do not give viewers an unnecessary reason to click away.
Prioritize audience retention, emotional engagement, storytelling quality, and viewer satisfaction.
Write the complete, polished, voiceover-ready script. No outlines, production notes, timestamps, or explanations—just the script itself.
```

**Then:**
```
good

now give me the final script as a docx file
```

- **Result:** the 1,947-word script (`research/VIDEO1_SCRIPT.md` and `research/VIDEO1_SCRIPT.docx`).

---

## Stage 4. The voice (9 December)

**Your prompts:**
```
give me the prompt to generate the best male voiceover voice for this video
```
```
VOICE DESRIPTION SHOULD BE UNDER 30 SECONDS
```
```
do you think male voice is best or female?
```
```
so our go take on this one is male or female?
```

**Prompt you pasted into the voice tool (ElevenLabs Voice Design): voice description**
```
Deep, warm American male narrator, late 50s, General American accent, slight natural gravel. Calm, steady and sincere, like a respected history teacher telling a true story to veterans. Measured pace with natural pauses. Clear, crisp diction. Conversational and understated, never theatrical or trailer-like, with a hint of dry humor. Close-mic, studio-quality recording, no music or noise.
```

**Preview text** (to hear the voice on the hook itself):
```
In July of 1966, the afternoons around Parris Island averaged eighty-eight and a half degrees. Twenty-one hundred miles away, the afternoons in San Diego averaged seventy-four. Same Marine Corps. Same eight weeks. Same title at the end. And Marines have been arguing about it ever since.
```

**Settings:**
- Stability about 50%, Similarity about 75%, Style 0–15%.
- Speed 0.88–0.90 for the section takes.
- Write "La Jolla" as "La Hoya" so the voice says it right.

---

## Stage 5. Voiceover review and regeneration (9 December)

**Prompt** (with the first full voiceover attached):
```
Here's the generated voice-over for our finalized script. Review it and confirm whether it's production-ready or needs refinement. If approved, outline our next steps for image generation, including the ideal number of images, visual style, timestamp alignment, historical accuracy and audience retention strategy. Explain the recommended workflow before we begin generating images. Do not compromise quality or historical accuracy. Aim for premium documentary quality.
```

- **Result:** not approved. The voice had added a line that isn't in the script ("It's truly an honor to be here with you tonight") and read too fast. Review and picture plan: `research/VIDEO1_VO_REVIEW_AND_VISUAL_PLAN.md`.

**Then:**
```
give me the section that i need to regenerate
```
```
now give me each section so i can generate the voice over individually
```

**Prompts you pasted into the voice tool:** the 9 section texts in `research/VIDEO1_VO_SECTIONS.md`, one generation each, with the same voice and settings:

| # | Section | Words |
|---|---|---|
| 1 | Opening | 156 |
| 2 | The eight weeks | 185 |
| 3 | Who went where | 146 |
| 4 | The ground | 244 |
| 5 | The heat | 341 |
| 6 | The rifle range | 285 |
| 7 | The drill instructors | 290 |
| 8 | The verdict | 219 |
| 9 | Call to action | 81 |

**Then** (with the 9 takes attached):
```
here are the first 5 sections

i cant attatch more than 5 at once so i will attatch the remaining 4
```
```
how do i give it one listen for accent and stress on Parris Island, Dutch Flat, Wallace Greene, Wet Bulb Globe, Van Horn and esprit de corps. A machine can't judge those.
```
```
how will i merge the 9 sections clips into one whole voice?
```
```
where is the merge version ? resend it
```

- **Result:** all 9 takes approved. I joined them with natural pauses into one master voiceover (12:59), levelled to YouTube's loudness standard, and timed every word against the script.

---

## Stage 6. Pictures (9 December)

**Prompt:**
```
Go
```
- **Result:** the timed shot list, 167 shots (`research/VIDEO1_SHOT_LIST.xlsx`), and the caption file (`research/VIDEO1_CAPTIONS.srt`).

**Then:**
```
how  will the picture generation be done for this video?
```
```
go ahead
```
- **Result:** no AI pictures, because the brief allows real photographs and film only. Instead:
  - 50 clips from four public-domain Marine Corps films
  - about 120 original graphics, maps, charts and labels made from the sources
  - 24 highlighted pages from the official Marine Corps histories
  - present-day photos from the Library of Congress

  They're in `production/clips/INDEX.md`, `production/graphics/`, `production/documents/` and `production/stills/`.

---

## Stage 7. The edit (9 December)

**Prompt:**
```
since you have the videos and files

run the full editing and give it some editing in case another video has used the footage

run the full and best editing
```
- **Result:** the full 12:59 edit with this channel's own treatment. Every film shot gets the same archive grade, film grain, 90% speed and a slow drift, inside a framed 16:9 picture. The edit also has split screens, the running scorecard, and on-screen dates and sources. See `production/edit/EDIT_NOTES.md`.

**Prompt:**
```
complete the final checks and fix all issues
```
- **Result:** every shot checked by machine and by eye, and 12 problems fixed: a clipped title, a wrong footage date, labels and credits, the end screen, jumps at cuts, frozen graphics and a caption break. The list is in `production/edit/EDIT_NOTES.md`, under "Final check".

---

## Stage 8. The thumbnail (10 December)

**Prompt:**
```
give me the best thumbnail prompt for our script and video
```

**Prompt you pasted into the image editor, with the two real film frames (`production/thumbnail/PHOTO1_…` and `PHOTO2_…`) attached:**
```
Make a YouTube thumbnail, 1280x720, using ONLY the two photos I uploaded.

STRICT RULE: do not draw, add, replace or redraw any person, face, hat, badge, uniform, rifle or building. You may only crop, scale, position, light-clean (denoise, sharpen) and colour-grade the photos. Faces must stay exactly the real men in the photos.

Layout: split screen, two equal halves, divided by a thin cream vertical line.
- Left half: PHOTO 1, the Parris Island drill instructor. Crop tight: hat brim near the top edge, face filling the half, eyes on the upper third line.
- Right half: PHOTO 2, the San Diego drill instructor. Same crop and same face size as the left.

Grade: left half hot (warm orange-red, a little more contrast, slight heat haze in the sky only). Right half cool (steel blue, calm, slightly brighter). Both keep a light film grain so they read as real 1960s film.

Text: heavy condensed sans serif (Anton or Inter Black), with a dark outline and soft shadow so it reads on any background:
- Top of left half: "PARRIS ISLAND" in cream #ECE4D3.
- Top of right half: "SAN DIEGO" in cream #ECE4D3.
- Bottom of left half, very large: "88°" in rust orange #D2673F.
- Bottom of right half, very large: "74°" in steel blue #5E90BC.
Nothing else: no year, no title words, no arrows, no emoji, no logo, no extra faces.

Keep the bottom-right corner clear (YouTube's time stamp goes there). It must still read clearly at 168x94 pixels, the size on a phone.
```

**Then:**
```
the 2 photos you uploaded , where are they?
```
Then you sent the finished thumbnail for review.

- **Result:** approved, and converted to `production/VIDEO1_THUMBNAIL_FINAL.jpg`.

---

## Stage 9. Channel setup and upload (10–11 December)

**Prompts:**
```
okay so now give me my channel details
```
```
channel tag?
```
```
channel tag is same as keyword?
```
```
whats the title description and tag ?
```
```
is channel tag different from this new tag?
```
```
thumbnail?
```
```
the tags are kind of small
```
```
what is the comment you want me to pin?
```

- **Result:**
  - The channel name, description, keywords, banner and profile picture are in `production/channel/`.
  - The upload package (title, description with chapters and sources, 25 tags, settings) is in `research/VIDEO1_UPLOAD.md`.
  - The pinned comment is in our chat.

---

## For Video 2: the same steps, with what Video 1 taught us

1. **Length.** In the script prompt, ask for **17 to 24 minutes (about 2,600 to 3,400 words)**, not 13 to 15. In the brief's data, new channels with videos under 15 minutes reached 1,000 subscribers far less often.
2. **Sections from the start.** Ask for the script **split into voiceover sections** right away. Generating section by section avoided the made-up line and the rushed pace of the first full take.
3. **Pronunciation.** Put the spellings in the section text from the start (like "La Hoya"), and listen once for names and terms before approving.
4. **Same voice.** Keep the same voice, description and settings on every video so viewers recognise the channel.
5. **Same rules.** Real photographs and film only, every fact sourced, no invented veterans or quotes, and a different structure from Video 1 so the channel never looks templated.
