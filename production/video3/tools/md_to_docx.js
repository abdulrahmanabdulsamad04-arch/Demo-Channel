// Turn a simple Markdown script (title, ## headings, paragraphs, - lists, ``` blocks, **bold**, *italic*) into a Word file.
// Usage: node md_to_docx.js in.md out.docx
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Footer, AlignmentType, PageNumber, BorderStyle, ShadingType } = require('docx');
const [, , IN, OUT] = process.argv;
const FONT = 'Georgia';
const lines = fs.readFileSync(IN, 'utf8').split('\n');

function runs(text, base = {}) {
  // **bold** and *italic* and `code`
  const out = [];
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const t = m[0];
    if (t.startsWith('**')) out.push(new TextRun({ text: t.slice(2, -2), bold: true, ...base }));
    else if (t.startsWith('`')) out.push(new TextRun({ text: t.slice(1, -1), font: 'Consolas', ...base }));
    else out.push(new TextRun({ text: t.slice(1, -1), italics: true, ...base }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}

const children = [];
let inCode = false, para = [];
const flush = () => {
  if (para.length) { children.push(new Paragraph({ style: 'Body', children: runs(para.join(' ')) })); para = []; }
};
for (const raw of lines) {
  const l = raw.replace(/\s+$/, '');
  if (l.startsWith('```')) { flush(); inCode = !inCode; continue; }
  if (inCode) {
    if (l.trim()) children.push(new Paragraph({ style: 'VO', children: [new TextRun(l)] }));
    continue;
  }
  if (l.startsWith('# ')) { flush(); children.push(new Paragraph({ style: 'Title', children: [new TextRun(l.slice(2))] })); continue; }
  if (l.startsWith('## ')) { flush(); children.push(new Paragraph({ style: 'H', children: [new TextRun(l.slice(3))] })); continue; }
  if (l.startsWith('- ')) { flush(); children.push(new Paragraph({ style: 'Body', bullet: { level: 0 }, children: runs(l.slice(2)) })); continue; }
  if (!l.trim()) { flush(); continue; }
  para.push(l.trim());
}
flush();

const doc = new Document({
  creator: 'Olive Drab Years',
  styles: {
    default: { document: { run: { font: FONT, size: 24 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', next: 'Body', quickFormat: true,
        run: { font: FONT, size: 34, bold: true, color: '1F2A33' },
        paragraph: { spacing: { before: 0, after: 300, line: 300 }, keepNext: true,
          border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: '8A939B', space: 8 } } } },
      { id: 'H', name: 'Section heading', basedOn: 'Normal', next: 'Body', quickFormat: true,
        run: { font: FONT, size: 27, bold: true, color: '1F2A33' },
        paragraph: { spacing: { before: 360, after: 160 }, keepNext: true } },
      { id: 'Body', name: 'Body', basedOn: 'Normal', quickFormat: true,
        run: { font: FONT, size: 24 }, paragraph: { spacing: { before: 0, after: 180, line: 340 }, widowControl: true } },
      { id: 'VO', name: 'Voiceover text', basedOn: 'Normal', quickFormat: true,
        run: { font: FONT, size: 24 },
        paragraph: { spacing: { before: 0, after: 160, line: 340 }, indent: { left: 360, right: 360 },
          shading: { type: ShadingType.CLEAR, fill: 'F2EFE8', color: 'auto' } } },
    ],
  },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 18, color: '8A939B' })] })] }) },
    children,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(OUT, b); console.log('written', OUT, b.length); });
