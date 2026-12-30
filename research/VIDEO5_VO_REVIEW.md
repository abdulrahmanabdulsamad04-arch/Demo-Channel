# Video 5: voiceover review (30 December 2026)

13 sections received. Each was transcribed on its own and compared word by word with `research/VIDEO5_VO_SECTIONS.md`. Every doubtful spot was cut out and re-heard on its own.

| Section | Length | Loudness | Peak | Verdict |
|---|---|---|---|---|
| 1. Opening | 61.5 s | −14.0 LUFS | −0.2 dB | Approved |
| 2. The safe bases | 92.0 s | −14.3 | −0.4 | Approved |
| 3. Udorn | 44.3 s | −14.7 | −1.2 | Approved |
| 4. Sentinel Echo | 92.6 s | −13.3 | −0.3 | Approved |
| 5. 10:25 p.m. | 54.4 s | −13.8 | −0.4 | Approved |
| 6. Twenty minutes at the plane | 58.5 s | −14.1 | −0.4 | Approved |
| 7. The crew and the fire | 42.0 s | −13.6 | −0.4 | Approved |
| 8. The response | 57.6 s | −15.0 | −0.5 | Approved |
| 9. The long night | 27.5 s | −14.1 | −0.4 | Approved |
| 10. Daybreak | 37.2 s | −14.8 | −0.4 | Approved; pauses widened in the master |
| 11. The count | 30.9 s | −14.6 | −0.6 | Approved |
| 12. After Udorn | 74.1 s | −13.1 | −0.3 | Approved |
| 13. Your turn | 55.2 s | −13.6 | −0.5 | Approved |

## What the check found

- **Every word is there, in order, in all 13 sections.** The long transcription showed 30 differences:
  - 25 are how the transcriber writes things, not what the voice says: "C 141", "1960s", "F 4", "RF 101", "HH 43", "432nd", "watchtowers", "hardcore", "everyone", "flare ship" and "hospital staff".
  - The other 5 needed a listen, and all passed when cut out and heard on their own:
    - **The channel name (section 1):** "all of Drab Years" in the long transcription. On its own: "This is Olive Drab Years."
    - **"Four thirty-second wing" (section 3):** with the transcriber told to write numbers in words, it hears "four thirty-second", with no "hundred".
    - **"Udorn" (sections 3, 4, 12 and 13):** written as "U-Dorn", "Udon" and "Uthorn" in the long transcription. All ten instances heard on their own read "Udorn".
    - **"Oo-Tapao" (sections 12 and 13):** heard as "Oodapow" and "Utapau". Told the place names, the transcriber writes "U-Tapao". That is close to how Americans said it.
- **The times are spoken as written:** "twenty-five past ten", "five past two" and "half past two".
- **No pause of a second or more** inside any section. No clipping.
- **The tease** for the next video (the sentry dogs) was recorded as written.

## One fix: the pace of section 10

- **The problem:** "Daybreak" is the moment the Thai guard is found, and it was asked for slow. It came out the fastest of the 13, at 173 words a minute against a median of about 153.
- **The fix:** the 6 pauses after its sentences were each widened by 0.5 s, cutting at the quietest point of the existing pause, so no word is touched (`production/video5/tools/pace_s10.py`).
- **The result:** 37.2 → 40.2 s, 160 words a minute.
- **Not needed:** a new take.

## The master

- `VIDEO5_VO_MASTER.wav` (and .mp3): **12:25.6**, −14.0 LUFS, peak −3.7 dB.
- **Gaps:** 1.3 s between sections, and a longer beat before:
  - the attack: 1.6 s
  - daybreak: 1.8 s
  - the count: 1.6 s
  - the aftermath: 1.5 s
  - the ending: 1.6 s
- **Section starts:**
  - 0:00 Opening
  - 1:02 The safe bases
  - 2:35 Udorn
  - 3:21 Sentinel Echo
  - 4:55 10:25 p.m.
  - 5:50 Twenty minutes at the plane
  - 6:50 The crew and the fire
  - 7:33 The response
  - 8:31 The long night
  - 9:01 Daybreak
  - 9:42 The count
  - 10:14 After Udorn
  - 11:30 Your turn
- **Word times:** `research/data/video5_vo_word_times.json` (1,765 script words, none out of order).
- **Section offsets:** `research/data/video5_vo_section_offsets.json`.
- **Tool:** `production/video5/tools/assemble_vo.py`.
