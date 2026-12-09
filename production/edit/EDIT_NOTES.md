# Video 1: edit notes

**Result:** `VIDEO1_FINAL_1080p.mp4`, 12:58.9, 1920×1080, 30 fps, H.264 (about 20 Mbps) with AAC 320 kbps: the master to upload. The audio is mastered to -14.0 LUFS with peaks at -1.6 dB. A 1080p copy at about 3.7 Mbps (under 400 MB) and a 720p review copy were also made for sending. The video files are too large for the repository, so they were delivered directly.

## The treatment (what makes this edit ours)

The same public-domain films may appear on other channels. This edit uses them in its own way:

- **Framing:** 4:3 archival film sits in a 16:9 frame over a soft, darkened, blurred copy of itself. Nothing is cropped away, and the frame always reads as archival.
- **Grade:** one warm archival grade on every film shot (a gentle colour curve, slightly lower saturation, a touch more contrast), plus fine film grain.
- **Motion:** every film shot runs at 90% speed with a slow lateral drift. Photos and documents get a slow push-in, and graphics a very slow one, so no shot is ever a frozen frame. Consecutive shots of the same picture share one continuous move, so nothing jumps at a cut, and a document's printed source line stays fixed while the page moves.
- **Sequencing:** about 4.7 seconds a shot on average, every shot chosen for its line of narration, with split screens comparing the two depots and a running scorecard.
- **Our material:** 100+ original graphics, highlighted pages from the official histories, our own maps and charts from NOAA records, and the narration.
- **Labels:** archival film is dated on screen where a viewer could take it for 1966 (the opening shot, every 1973 San Diego shot, both halves of every split screen), and every present-day photo is labelled "today" with its credit. A label that carries over a cut stays put instead of fading in again.

The narration, research, graphics and sequencing are what make the video original under YouTube's reused-content rule. The grade and motion make the footage look like this channel's.

## Final check (9 Dec 2026)

Checks run on the finished master:

| Check | Result |
|---|---|
| Every one of the 167 shots: planned length to the frame, 1920×1080, 30 fps | Pass (23,368 frames, 12:58.9) |
| One frame of every shot looked at by eye (contact sheets) | Pass after the fixes below |
| Black frames | Only the intended fade at the very end |
| Silences | Only the intended pauses between sections |
| Frozen picture | None of 2 seconds or longer (was about 75 stretches on still graphics; fixed with a slow push-in) |
| Cuts inside one continuous shot | Seamless (measured: the change at the cut is no bigger than normal motion) |
| Loudness | -14.0 LUFS integrated, peak -1.6 dB |
| Captions | 206 cues, no overlaps, every word matches the script |

Fixed:

1. "HOLLYWOOD MARINES" ran off both edges of the frame. Resized to fit.
2. The opening label said "PARRIS ISLAND · JULY 1966" over early-1960s film. It now dates the film: "U.S. MARINE CORPS FILM · EARLY 1960s · PARRIS ISLAND".
3. Split screens: the left halves had no date. Every split now dates both halves, and labels and photo credits stay inside their own half (the marsh credit used to run across the centre line).
4. Label boxes were wider than their text. They now fit it.
5. Pvt. Van Horn's caption let the document text show through and repeated the source line. The panel is now opaque and the duplicate line is gone.
6. Beat 31 now shows the U.S. Capitol (Highsmith, Library of Congress) instead of a text card.
7. End screen: the placeholder boxes and the words "next video", "best for you" and "subscribe" were baked into the picture. It is now a darkened colour-guard shot with one line of text. The on-screen line no longer claims veterans have checked this video; it asks them to help get it right.
8. Same-picture cuts (beats 111-112, 138-139, the marsh in 68-70) used to restart their zoom, so the picture jumped at the cut. Each picture now has one continuous move.
9. Beats 68-70: the 1973 film on the right jumped back two seconds at the cut and repeated itself. It now plays straight through. The sideways drift on film also continues across a cut (beats 1-2, 68-70) instead of snapping back.
10. Labels that carry over a cut used to fade out and in again. They now stay put.
11. Document pages: the push-in cropped their printed source line. That line now stays fixed while the page moves.
12. Caption 86 split "twenty-eight" across two lines. Fixed.

## Stand-ins to swap later (optional)

These beats use a stand-in until the real image is found (see `production/STILL_NEEDED.md`):

| Beat | Stand-in now | Swap for |
|---|---|---|
| 27 | Map of Vietnam | Marines arriving in Vietnam, 1966 |
| 28 | "The Draft" card | Selective Service induction order |
| 30 | Chronology entry with a lower third | Greene portrait |
| 35 | Film: paperwork close-up | Recruiting station photo |
| 41, 67 | Airport map | 1960s aerial of the depot and Lindbergh Field |
| 55, 56 | "Sand fleas" card | Biting midge photo |
| 62 | Dutch Flat map | Early depot construction |
| 64 | 1962 history page | Dredging photo |
| 85 | July temperature chart | Period thermometer |
| 91 | Heat-index diagram | Heat-index instrument |
| 99 | "Still in use" card | Heat flag board today |
| 100 | Parris Island aerial | Football practice in the heat |
| 108, 110 | Camp Matthews maps | Camp Matthews photos (UC San Diego, permission) |
| 113 | Chronology page | Camp Matthews range, 1964 |
| 114, 115 | Cards | Land transfer photo; UC San Diego today |
| 161 | Greene quote card | Greene portrait |

## Re-rendering

`build_edl.py` writes `edl.json`, one entry per beat: frame-exact start and length, the base picture, overlays and fades. `render.py` renders one beat or all of them, and `assemble.sh` (in the session scratchpad) joins them with the voiceover. To swap a stand-in, put the new image or clip at that beat in `build_edl.py`, re-render that one beat, and reassemble. Nothing else moves.

## Not included

- **Music:** add a track from the YouTube Audio Library about 22-25 dB under the voice. Leave the Ribbon Creek line and the final verdict without music.
- **Burned-in captions:** captions go up as the separate file `research/VIDEO1_CAPTIONS.srt`.
