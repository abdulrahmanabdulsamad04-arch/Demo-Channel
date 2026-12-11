const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  BorderStyle, AlignmentType, LevelFormat, HeadingLevel, PageBreak, Footer, PageNumber
} = require('docx');

const FONT = 'Arial';
const OLIVE = '4B5320', GOLD = 'D9A742', INK = '1F2420', MUTED = '5F6358', BOX = 'F4F1E8', HEADBG = 'E6E2D3';
const PAGE_W = 11906, MARGIN = 1300, TEXT_W = PAGE_W - 2 * MARGIN; // A4

// ---------- helpers ----------
const r = (text, o = {}) => new TextRun({ text, font: FONT, ...o });
const p = (children, o = {}) => new Paragraph({ children: Array.isArray(children) ? children : [r(children)], spacing: { after: 120 }, ...o });
const bullet = (children, level = 0) => new Paragraph({ children: Array.isArray(children) ? children : [r(children)], numbering: { reference: 'bullets', level }, spacing: { after: 60 } });
const h1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [r(t)] });
const h2 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [r(t)] });
const label = (t) => new Paragraph({ children: [r(t.toUpperCase(), { bold: true, size: 17, color: OLIVE })], spacing: { before: 160, after: 60 }, keepNext: true });

const noBorder = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
// a shaded box holding a prompt (each array item is one paragraph; strings starting with "- " become bullets)
function box(lines, fill = BOX) {
  const kids = lines.map((ln) => {
    if (ln.startsWith('- ')) return new Paragraph({ children: [r(ln.slice(2), { size: 20 })], numbering: { reference: 'boxbullets', level: 0 }, spacing: { after: 40 } });
    if (ln === '') return new Paragraph({ children: [r('', { size: 10 })], spacing: { after: 0 } });
    return new Paragraph({ children: [r(ln, { size: 20 })], spacing: { after: 80 } });
  });
  return new Table({
    width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: [TEXT_W],
    rows: [new TableRow({ cantSplit: true, children: [new TableCell({
      width: { size: TEXT_W, type: WidthType.DXA },
      shading: { type: ShadingType.CLEAR, fill, color: 'auto' },
      margins: { top: 140, bottom: 100, left: 220, right: 220 },
      borders: { top: noBorder, bottom: noBorder, right: noBorder, left: { style: BorderStyle.SINGLE, size: 24, color: GOLD } },
      children: kids,
    })] })],
  });
}
const gap = () => new Paragraph({ children: [r('')], spacing: { after: 60 } });

function step(title, { goal, send, to = 'Claude', prompt, get, note }) {
  const out = [h2(title)];
  if (goal) out.push(p([r('Goal: ', { bold: true }), r(goal)], { keepNext: true }));
  if (prompt) { out.push(label(`Prompt: ${to}`)); out.push(box(prompt)); }
  if (send) out.push(p([r('Send: ', { bold: true }), r(send)], { spacing: { before: 120, after: 120 } }));
  if (get) out.push(p([r('You get: ', { bold: true }), r(get)], { spacing: { before: 120, after: 120 } }));
  if (note) out.push(p([r(note, { italics: true, color: MUTED })]));
  return out;
}

function table(headers, rows, widths) {
  return new Table({
    width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths,
    rows: [headers, ...rows].map((row, i) => new TableRow({ tableHeader: i === 0, children: row.map((t, j) => new TableCell({
      width: { size: widths[j], type: WidthType.DXA },
      shading: i === 0 ? { type: ShadingType.CLEAR, fill: HEADBG, color: 'auto' } : undefined,
      margins: { top: 80, bottom: 80, left: 120, right: 120 },
      children: [new Paragraph({ children: [r(t, { bold: i === 0, size: 19 })] })],
    })) })),
  });
}

// ---------- content ----------
const body = [];
body.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [r('Olive Drab Years')] }));
body.push(p([r('How to make a video, stage by stage', { size: 30, color: OLIVE, bold: true })], { spacing: { after: 80 } }));
body.push(p([r('The workflow that produced Video 1, cleaned up for Video 2 and every video after it. Each step has one prompt. Send it, check what comes back, then go to the next step.', { color: MUTED })], { spacing: { after: 240 } }));

body.push(h1('The whole process at a glance'));
body.push(table(['#', 'Stage', 'You send', 'You get'], [
  ['1', 'Topic and facts', 'Prompt 1', 'Sourced facts and an outline'],
  ['2', 'Title', 'Prompt 2', 'One title and two test titles'],
  ['3', 'Script', 'Prompt 3', 'Script (.docx) in voiceover sections'],
  ['4', 'Voiceover', 'Sections from ElevenLabs + Prompt 4', 'One approved master voiceover'],
  ['5', 'Pictures', 'Prompt 5', 'Shot list, footage, graphics, captions'],
  ['6', 'Edit and final check', 'Prompt 6', 'The finished 1080p video'],
  ['7', 'Thumbnail', 'Prompt 7, then the image-editor prompt', 'A checked 1280×720 thumbnail'],
  ['8', 'Upload', 'Prompt 8', 'Title, description, tags, pinned comment'],
  ['9', 'After upload', 'Prompt 9 (48 hours later)', 'What to change next'],
], [500, 2300, 3000, 3306]));
body.push(gap());
body.push(p([r('In every prompt, replace the words in [brackets]. ', { bold: true }), r('Everything else stays the same from video to video.')]));

body.push(h2('Rules that apply at every stage'));
[
  'Real photographs and film from the period only. No AI pictures of people, uniforms, weapons or buildings.',
  'Every fact has a source, listed in the description. Anything that is an estimate is called one.',
  'No invented veteran, quote or “one recruit” story. Narration in the third person.',
  'Length 17 to 24 minutes. One video every 2 to 3 days.',
  'Change the structure from video to video, so the channel never looks like a template.',
  'Keep drill-instructor language out of the title, thumbnail and opening.',
].forEach((t) => body.push(bullet(t)));

// ---------- stages ----------
body.push(new Paragraph({ children: [new PageBreak()] }));
body.push(h1('Stage 1. Topic and facts'));
body.push(...step('Step 1: Pick the topic and source it', {
  goal: 'a topic nobody has made well, with every fact checked before a word of script is written.',
  prompt: [
    'Video [N] for Olive Drab Years. Following our channel brief and research rules, pick the best topic in this direction: [e.g. the Air Force in the 1960s].',
    '- Search YouTube for the idea (default order, and sorted by views for the last month) and tell me whether it is still open.',
    '- Research it from primary sources: the services’ official histories, government records, the National Archives.',
    '- Give me a list of sourced facts and an outline. Mark estimates as estimates and drop anything you can’t source.',
  ],
  get: 'a facts file and an outline in the repository.',
}));

body.push(h1('Stage 2. Title'));
body.push(...step('Step 2: Find the title', {
  goal: 'a title people want to click, that fits what has worked in this niche.',
  prompt: [
    'Find the best title for Video [N] from the facts and outline. It must be one sentence under 90 characters, without “Documentary” or “|”, and must not copy an existing title. Check it on YouTube, then give me one recommended title and two alternatives for Test & Compare.',
  ],
  get: 'the title, two test titles and the evidence behind them.',
}));

body.push(h1('Stage 3. Script'));
body.push(...step('Step 3: Write the script', {
  goal: 'a script that holds attention to the end, already split for the voice tool.',
  prompt: [
    'Write the script for Video [N] using the title and the sourced facts.',
    '- 17 to 24 minutes (about 2,600 to 3,400 words).',
    '- A hook in the first 10 to 15 seconds that delivers on the title and thumbnail.',
    '- Curiosity, open loops and re-hooks throughout. No filler and no repetition.',
    '- Third-person, conversational and human. Every fact from our sources.',
    '- A clear payoff, then end on a question viewers can answer from their own service, and a short call to action.',
    'Split it into voiceover sections of 150 to 350 words. Spell hard names the way the voice should say them (for example “La Hoya” for La Jolla). Give me the script as a .docx file.',
  ],
  get: 'the script (.docx) and a sections file ready to paste into the voice tool.',
}));

body.push(h1('Stage 4. Voiceover'));
body.push(...step('Step 4a: Generate each section', {
  goal: 'one clean take per section, all in the same voice.',
  send: 'In ElevenLabs, use the channel voice (description and settings in the appendix). Generate each section separately, at speed 0.88 to 0.90. Section-by-section avoids the rushed pace and the invented line that a single full-length take produced on Video 1.',
}));
body.push(...step('Step 4b: Have the takes checked and joined', {
  goal: 'catch missing, extra or changed words before the edit.',
  prompt: [
    'Here are the [number] voiceover sections for Video [N]. Check each one against the script for missing, extra or changed words, pace and pronunciation, and tell me which to regenerate. When all of them pass, join them into one master voiceover with natural pauses, at YouTube loudness (-14 LUFS).',
  ],
  get: 'a list of sections to redo (if any), then the master voiceover.',
}));
body.push(...step('Step 4c: Listen once yourself', {
  goal: 'judge what a machine can’t: accent and stress.',
  send: 'Play the master once and listen only for names, places and military terms. Regenerate any section where one sounds wrong, then repeat step 4b for that section.',
}));

body.push(h1('Stage 5. Pictures'));
body.push(...step('Step 5: Build the visuals', {
  goal: 'a picture for every line of narration, all real and all sourced.',
  prompt: [
    'Build the visuals for Video [N] from the master voiceover.',
    '- A timed shot list: one shot for each line of narration.',
    '- Real period film and photographs only, from public-domain US government sources (National Archives, DVIDS, the service history offices, Library of Congress).',
    '- Original graphics, maps and charts for numbers and places; highlighted pages from the official histories for key facts.',
    '- Label any footage that isn’t from the year described, and list every source.',
    'Also make the caption file from the exact script text.',
  ],
  get: 'the shot list, clips, graphics, document pages and caption file, plus a list of any shots still missing.',
}));

body.push(h1('Stage 6. Edit and final check'));
body.push(...step('Step 6: Edit, check and fix', {
  goal: 'the finished video, checked shot by shot before you see it.',
  prompt: [
    'Run the full edit for Video [N] with our channel treatment: archive film framed in 16:9, one grade, film grain, slow motion and drift, split screens, on-screen dates and sources. Then run the final checks (every shot by eye, black frames, silences, frozen pictures, loudness, captions), fix every issue, and send me the 1080p file and the list of fixes.',
  ],
  get: 'the finished 1080p video, a check report and the end-screen timing.',
}));

body.push(h1('Stage 7. Thumbnail'));
body.push(...step('Step 7a: Choose the frames', {
  goal: 'two real frames that show the video’s main contrast.',
  prompt: [
    'Pick the two best real frames from Video [N]’s footage for the thumbnail, and give me the image-editor prompt to finish it. The thumbnail must not repeat the title.',
  ],
  get: 'two frames and a filled-in image-editor prompt (template in the appendix).',
}));
body.push(...step('Step 7b: Finish it and have it checked', {
  goal: 'a thumbnail that reads on a phone and keeps the faces real.',
  send: 'Upload both frames to the image editor with the prompt. Then send the result to Claude: “Check this thumbnail for Video [N].” Claude compares the faces with the originals, tests it at phone size and converts it to a 1280×720 JPG.',
}));

body.push(h1('Stage 8. Upload'));
body.push(...step('Step 8: Get the upload package', {
  goal: 'everything to paste into YouTube Studio, in one place.',
  prompt: [
    'Give me the upload package for Video [N]: the final title, the description with chapters and sources, tags that use the 500-character limit, the comment to pin, and the upload settings.',
  ],
  get: 'the package to paste into Studio.',
}));
body.push(p([r('In YouTube Studio:', { bold: true })]));
[
  'Upload the video, the thumbnail and the caption file (.srt).',
  'Paste the title, description and tags. Set Category: Education, Made for kids: No, Altered or synthetic content: No (unless a realistic AI picture is used).',
  'Add the end screen (subscribe plus two videos) and put the video in the playlist.',
  'After publishing, post the pinned comment from the channel and pin it. Reply to every comment in the first week.',
].forEach((t) => body.push(bullet(t)));

body.push(h1('Stage 9. After upload'));
body.push(...step('Step 9: Report the numbers', {
  goal: 'steer the next video by real numbers, not guesses.',
  prompt: [
    'Video [N] after 48 hours: views [ ], impressions [ ], impressions click-through rate [ ], average view duration [ ], subscribers gained [ ]. Retention graph attached. What should I change, and what does it mean for the next video?',
  ],
  get: 'what to change in the title, thumbnail or opening, and what to carry into the next video.',
  note: 'Checkpoints from the brief: over 10,000 views in two weeks is a good start. If none of the first four videos passes 10,000, change the titles, thumbnails and first minute before making more.',
}));

// ---------- appendix ----------
body.push(h1('Appendix A. Prompts for other tools'));
body.push(h2('The channel voice (ElevenLabs Voice Design)'));
body.push(p('Made once for Video 1. Reuse the saved voice on every video so viewers recognise the channel.'));
body.push(label('Voice description: paste into ElevenLabs'));
body.push(box(['Deep, warm American male narrator, late 50s, General American accent, slight natural gravel. Calm, steady and sincere, like a respected history teacher telling a true story to veterans. Measured pace with natural pauses. Clear, crisp diction. Conversational and understated, never theatrical or trailer-like, with a hint of dry humor. Close-mic, studio-quality recording, no music or noise.']));
body.push(gap());
body.push(p([r('Settings: ', { bold: true }), r('Stability about 50%, Similarity about 75%, Style 0 to 15%, speed 0.88 to 0.90.')]));

body.push(h2('The thumbnail (image editor, with the two frames attached)'));
body.push(label('Prompt: paste into ChatGPT, Gemini or Photoshop'));
body.push(box([
  'Make a YouTube thumbnail, 1280x720, using ONLY the two photos I uploaded.',
  'STRICT RULE: do not draw, add, replace or redraw any person, face, hat, badge, uniform, weapon or building. Only crop, scale, position, light-clean (denoise, sharpen) and colour-grade the photos. Faces must stay exactly the real people in the photos.',
  'Layout: split screen, two equal halves, divided by a thin cream line. Left: PHOTO 1, [who it shows]. Right: PHOTO 2, [who it shows]. Same crop and face size on both sides.',
  'Grade: left half [warm / cool], right half [warm / cool]. Keep a light film grain on both.',
  'Text: heavy condensed sans serif with a dark outline. Top of each half: “[LEFT LABEL]” and “[RIGHT LABEL]” in cream #ECE4D3. Bottom of each half, very large: “[LEFT NUMBER OR WORD]” in rust #D2673F and “[RIGHT NUMBER OR WORD]” in steel blue #5E90BC. Nothing else.',
  'Keep the bottom-right corner clear for the time stamp. It must read clearly at 168x94 pixels.',
]));
body.push(gap());
body.push(p([r('Video 1 used: ', { bold: true }), r('PARRIS ISLAND / SAN DIEGO with 88° / 74°. Test version: “HOLLYWOOD MARINES?” in place of the numbers.')]));

body.push(h1('Appendix B. Done once, already finished'));
[
  'Channel name and handle: Olive Drab Years, @OliveDrabYears.',
  'Channel description, keywords, banner and profile picture (production/channel/).',
  'Phone verification at youtube.com/verify (needed for custom thumbnails and videos over 15 minutes).',
  'Still to do when you are ready: advanced features (ID check). They are needed for pinning comments, Test & Compare and links in descriptions.',
].forEach((t) => body.push(bullet(t)));

// ---------- document ----------
const doc = new Document({
  creator: 'Olive Drab Years', title: 'Olive Drab Years: how to make a video',
  styles: {
    default: { document: { run: { font: FONT, size: 21, color: INK }, paragraph: { spacing: { line: 276 } } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', next: 'Normal', run: { font: FONT, size: 52, bold: true, color: OLIVE }, paragraph: { spacing: { before: 0, after: 60 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: FONT, size: 30, bold: true, color: OLIVE }, paragraph: { spacing: { before: 320, after: 120 }, keepNext: true, outlineLevel: 0, border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: GOLD, space: 4 } } } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: FONT, size: 23, bold: true, color: INK }, paragraph: { spacing: { before: 220, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [
    { reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 260 } } } }] },
    { reference: 'boxbullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '–', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 300, hanging: 220 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1200, bottom: 1200, left: MARGIN, right: MARGIN } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [r('Olive Drab Years · video workflow · page ', { size: 16, color: MUTED }), new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: MUTED })] })] }) },
    children: body,
  }],
});
Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(process.argv[2], buf); console.log('written', process.argv[2]); });
