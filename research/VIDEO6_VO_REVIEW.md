# Video 6: voiceover review (2 January 2027)

13 sections received. Each was transcribed with faster-whisper medium.en and compared word by word with `VIDEO6_VO_SECTIONS.md`; doubtful words were transcribed again on their own, and checked with a second model (small.en).

## Result

- **11 sections approved as recorded:** 1, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13.
- **Section 1:** the take ran on into section 2, with its heading read aloud ("Two. The only service, 149 words."). It is cut at the clean silence at 59.45 s, before the heading. Nothing of section 1 is lost.
- **Sections 2 and 6, first takes:** both models hear "Tan Son **Hoot**" (sec 2 at 0:39, sec 6 at 0:14). The voice text now spells it "Tan Son Noot".
- **Differences that are only the transcriber:** 27 in all. Examples:
  - spelling: "Utapau", "Takli", "Phnom", "century dogs" for "sentry dogs"
  - numbers written as digits
  - "all of drab years", heard the same way in Video 5
  - "tie" for Thai, which is the right pronunciation
  - "handled them" and "that's" turned out fine when those spots were transcribed on their own
  - "Lachlan" for Lackland: the second model hears "Lackland"
- **Listen once:** section 3 at 0:24, "to attack at once". Both models hear "attack *it* once", most likely a reduced "at". Keep it unless it sounds wrong.

## Technical

- **Pace:** 136–171 words a minute; Video 5 averaged about 153.
  - Section 11 (171) is widened by 0.4 s at each sentence pause in assembly, as Video 5's section 10 was.
  - Sections 1 and 8 (about 166) are left as they are: the opening and an attack, where a quicker pace suits.
- **Loudness:** −14.8 to −13.0 LUFS as delivered. Each section is matched to −16, and the master is set to −14 LUFS.
- **Clipping:** none. Peaks are at most −0.02 dBFS on the real channels.

## Second takes of sections 2 and 6

Both models now hear "Tan Son Nhut", and both sections match the script word for word. **All 13 sections are approved.**

## Master

**File:** `VIDEO6_VO_MASTER.wav` / `.mp3`, **12:30.0** (750.0 s), −14.0 LUFS, true peak −3.4 dBFS, loudness range 3.0 LU.

**Joining:** sections are joined with 1.3 s between them, and a little longer before the enemy (5), Tan Son Nhut (6), Thailand (7), the return to U-Tapao (10), the ending question (12) and the verdict (13). Section 11 is paced by +0.4 s at 4 sentence pauses. Tool: `production/video6/tools/assemble_vo.py`.

**Whole-file check:** the master was transcribed end to end and compared with the script: 23 differences, all the transcriber's spellings or numbers.
- The long-file pass skipped one passage in section 6. That passage, transcribed on its own, is complete.

**Section starts:** 1 0:00.0, 2 1:00.6, 3 2:00.5, 4 3:02.7, 5 4:34.9, 6 5:11.3, 7 6:17.3, 8 7:14.3, 9 7:48.7, 10 8:19.8, 11 10:06.7, 12 10:35.6, 13 11:29.1.

**Data:** every script word is timed in `research/data/video6_vo_word_times.json` (1,838 words).
