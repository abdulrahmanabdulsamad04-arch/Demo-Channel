# Video 1: voiceover review and visual plan

Reviewed 9 December 2026. File: `In_July_of_1966__the.mp3` (ElevenLabs export).

## Verdict: not production-ready yet. One blocker, two refinements.

| Check | Result | Status |
|---|---|---|
| Script accuracy | A full word-by-word pass with the larger model matched the script at 96%. The only real difference is a **sentence the voice added that is not in the script**, at **1:17-1:20**: "It's truly an honor to be here with you tonight." Both models heard it. Everything else is the transcriber spelling numbers as digits or names differently ("Green", "Mathews"). No words are missing. | **Blocker** |
| Pace | 11:18 for 1,947 words = **172 words a minute** (160-186 in most minutes). The plan was about 145-150 for an audience in its 70s and 80s, and a 13-15 minute video. | Refine |
| Dramatic pauses | Every pause in the file is 0.25-0.67 s. The beats the script is built on ("Sand fleas." / "Twenty-eight to two." / "One man did." / "He didn't say which depot.") get the same half-second as every other sentence. | Refine |
| Loudness | -13.7 LUFS integrated, loudness range 2.7 LU. Fine for YouTube, which normalizes to about -14 LUFS. | OK |
| Peaks | True peak -0.3 dBTP. Master to -1.0 dBTP in the final mix. | Minor fix in the edit |
| Noise | Noise floor about -98 dB: clean | OK |
| Format | MP3, 128 kbps, 44.1 kHz stereo. Export WAV (or the highest bitrate your plan allows) for the final. | Minor |
| Pronunciation | The larger model heard "Corps' own words" and "esprit de corps" correctly. A machine can't judge accent or stress, so a person must listen to: La Jolla, Van Horn, Dutch Flat, "Wet Bulb Globe", Parris Island. | Listen once |

### How to fix it

**Recommended: regenerate the narration.** It fixes all three problems at once.

1. **Generate it in sections, not one 2,000-word pass.** Use the script's natural breaks: opening, the eight weeks, who went where, the ground, the heat, the rifle range, the drill instructors, the verdict, the call to action. Long single generations are where invented lines and drift tend to creep in (a known weakness of AI voices, observed here). A bad section can be redone alone.
2. **Slow it down to about 0.88-0.90 speed.** At that speed the 11:18 becomes about 12:50. With the pauses below added, it lands around 13:00-13:15.
3. **Put real silence at the beats.** Add about 1.0-1.2 s after "Sand fleas.", "Twenty-eight to two.", "One man did.", "The drill instructor." and "He didn't say which depot.", and about 1.5 s between sections. Do this in the editor, or with break tags if your voice tool supports them.
4. **Send the new file back for the same check:** a word-by-word comparison with the script, pace, pauses and loudness.

**Fallback (if you must keep this take):** cut **1:16.4-1:20.3** in the editor, which removes the invented sentence on silence at both ends. Then add the pauses above. The pace stays fast and the video lands around 11:40.

## Second take, in 9 sections: approved (9 December 2026)

| Section | Length | Words a minute | Matches the script | Loudness as delivered |
|---|---|---|---|---|
| 1. Opening | 1:01 | 154 | Yes | -14.0 LUFS |
| 2. The eight weeks | 1:14 | 150 | Yes; the invented line is gone | -14.2 |
| 3. Who went where | 0:54 | 163 | Yes | -14.2 |
| 4. The ground | 1:38 | 150 | Yes | -12.9 |
| 5. The heat | 2:14 | 153 | Yes | -14.0 |
| 6. The rifle range | 1:49 | 157 | Yes; "La Hoya" was heard as "La Jolla" | -14.5 |
| 7. The drill instructors | 1:59 | 146 | Yes | -14.6 |
| 8. The verdict | 1:25 | 154 | Yes | -13.8 |
| 9. Call to action | 0:29 | 167 | Yes | -15.0 |

Checked with a word-by-word transcription by the larger model. The only differences are the transcriber writing numbers as digits and spelling sound-alikes ("witch", "everyone").

**Master voiceover built from the nine sections** (`VIDEO1_VO_MASTER.wav` / `.mp3`; the timeline is in `VIDEO1_VO_MASTER_TIMELINE.json`):

- Total length **12:59**.
- Each section is set to the same loudness. The master measures **-16 LUFS** with a **-1.8 dBTP** true peak, which leaves room for music; master the finished video to -14 LUFS and -1 dBTP.
- **1.5 s** between sections, and **2.0 s** before the call to action, so "He didn't say which depot." lands.
- Extra pauses at the beats: "Same title at the end." +0.4 s; "Sand fleas." +0.3; "San Diego logged two." +0.4; "Twenty-eight to two." +0.6; "It never had room to shoot." +0.3; "One man did." +0.3; "The drill instructor." +0.3; "Six recruits drowned." +0.8. Each sits in silence (-70 dBFS or quieter at the edges), so there are no clicks.
- Still needs a person: one listen for accent and stress on Parris Island, Dutch Flat, Wallace Greene, Wet Bulb Globe, La Jolla, Van Horn and esprit de corps.

## Visuals: what to make, and what not to

### The one rule that protects quality and accuracy

**Do not generate AI images of people, uniforms, rifles, depot buildings or events.** These viewers were there. They will see a wrong cover, rifle or building in a second, and the comments will say so. YouTube also requires a label on realistic AI images of real places and events. It also lists "AI-generated content made with generic or unoriginal templates" among things that cannot be monetized. For a premium documentary of real history, the pictures should be real.

So the visual plan is **archival first, own graphics second, AI almost never.**

| Visual type | How many (for about 13 minutes) | Used for |
|---|---|---|
| Archival photographs, 1960s, dated and placed | 55-65 | Both depots, recruits, drill instructors, rifle ranges, the marsh, the bay |
| Archival film clips | 25-35 | Motion in the hook and in each section's opening seconds |
| Original graphics (maps, charts, number cards, quote cards, scorecard) | 20-25 | Every number and every quote in the script |
| Public-domain nature and detail images (real, not AI) | 5-10 | The biting midge (for example from the CDC image library), marsh grass, tidal creek |
| AI-generated images | **0-5, only non-specific textures** (paper, map backgrounds) | Never anything a viewer could take for a real 1966 scene |
| **Total visual changes** | **about 130-150** | **An average of one every 5-6 s; every 3-4 s in the first minute** |

### Matching the pictures to the narration exactly

Once the final voiceover is locked, I transcribe it with a timestamp for every word and build a **shot list**: one row for each visual beat (about 140). Each row has:

- start and end time, to a tenth of a second
- the exact line being spoken
- the visual: archival photo / film / graphic / detail
- what it must show, and the exact search terms and archive to look in
- the on-screen text, if any (for example "88.5°F vs 74.4°F, July 1966")
- an accuracy note (the year and depot it must match; what to avoid)
- source link and rights status, filled in as each item is found

The same transcript becomes an **accurate caption file (SRT)**. Upload it instead of relying on YouTube's automatic captions. Many older viewers watch with captions, and automatic captions will get "Parris" and "esprit de corps" wrong.

### Historical accuracy rules for every visual

1. **The right decade, labelled.** Use 1960s images, ideally 1962-1968. Anything from another decade gets its year on screen, or is cut.
2. **The right depot.** Never show Parris Island while the narration is about San Diego, or the other way round. Every image is tagged with its depot when it is found.
3. **No film clips from Full Metal Jacket.** It is copyrighted. A title card is enough.
4. **Ribbon Creek: no reenactment and nothing dramatic.** A still of the tidal marsh, then move on.
5. **Van Horn and the last round at Camp Matthews:** no photo of him is known. Use dated Camp Matthews photographs; UC San Diego's library holds a Camp Matthews collection, so check its rights.
6. **Every number on screen comes from the facts file,** with a small source line: NOAA, the Marine Corps chronology, the 1962 depot histories.
7. **No colorizing,** unless the image is clearly labelled "colorized".
8. **A rights log for every item.** US government works (National Archives, Marine Corps, Navy, Library of Congress) are generally public domain, but collections also hold donated or press photos that are not. Watermarked copies from resellers are out.

### Visual retention plan (built into the shot list)

- **First 15 seconds:** two numbers on screen, 88.5° then 74°, over real footage of each depot. Then "Hollywood Marines" as a text beat. The fastest cuts in the video.
- **A running "depot scorecard" graphic.** It first appears after the heat section ("On heat, this isn't close"), updates after the rifle range and the drill instructors, then fills in completely at the verdict. Viewers wait to see it finished.
- **A different kind of visual every 45-60 seconds:** a map (both depots, Camp Matthews, Camp Pendleton), a chart (the July 1966 highs, 28 days against 2), a quote card (the Commandant; the drill instructor's charge), a number reveal.
- **Slow movement on every still** (a 5-8% zoom or pan). No frozen frame longer than about 6 seconds.
- **Large, high-contrast on-screen text,** held for at least 4-5 seconds, sized for older eyes on a TV.
- **YouTube chapters** at each section: the eight weeks, the ground, the heat, the rifle range, the drill instructors, the verdict.
- **One consistent look:** the same typeface, colours and grain on every graphic, with archival footage left as it is. Vary the motion and the mix of shots so it doesn't look templated.

## Workflow, in order

1. **Fix the voiceover** (regenerate as above) and send me the new file. I check it the same way.
2. **Lock the audio.** I build the timestamped shot list and the caption file from it.
3. **Source the archival material** against the shot list. I can search the Library of Congress and Wikimedia Commons directly and suggest search terms for the National Archives. The Marine Corps websites block automated access, so those searches are yours. Each find goes into the rights log.
4. **Make the original graphics:** maps, the weather chart, number cards, quote cards and the scorecard. I can produce these at 1920×1080 or 4K in one consistent style, from the sourced numbers only.
5. **Fill gaps only where nothing real exists,** with a graphic first. AI textures come last, and no people.
6. **Edit** against the shot list. Then master the audio to -14 LUFS and -1 dBTP, upload the caption file and add chapters.
7. **Final accuracy pass:** every visual checked against its tag (year, depot, source) and every on-screen number against the facts file, before upload.
