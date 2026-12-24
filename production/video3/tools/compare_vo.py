import json, re, difflib, sys
D = '/tmp/claude-0/s/442011283251/scratchpad/v3/vo/'
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()
ORD = {'one': 'first', 'two': 'second', 'three': 'third', 'five': 'fifth', 'eight': 'eighth', 'nine': 'ninth', 'twelve': 'twelfth'}

def under100(n):
    if n < 20: return ONES[n]
    return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])

def words(n):
    if n < 100: return under100(n)
    if n < 1000: return ONES[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' and ' + under100(n % 100))
    if n < 1_000_000:
        return words(n // 1000) + ' thousand' + ('' if n % 1000 == 0 else (' and ' if n % 1000 < 100 else ' ') + words(n % 1000))
    return words(n // 1_000_000) + ' million' + ('' if n % 1_000_000 == 0 else ' ' + words(n % 1_000_000))

def year(n):
    return under100(n // 100) + ' ' + (under100(n % 100) if n % 100 >= 10 else 'oh ' + ONES[n % 100])

def ordinal(n):
    w = words(n).split()
    last = w[-1]
    w[-1] = ORD.get(last, last[:-1] + 'ieth' if last.endswith('y') else last + 'th')
    return ' '.join(w)

def numtok(t):
    t = t.replace(',', '')
    m = re.fullmatch(r'\$?(\d+)(st|nd|rd|th)?', t)
    if m:
        n = int(m.group(1))
        if m.group(2): return ordinal(n)
        if 1900 <= n <= 1999 and not t.startswith('$'): return year(n)
        return words(n)
    m = re.fullmatch(r'(\d+)[.:](\d+)', t)
    if m:  # 98.8 or 2:22
        return words(int(m.group(1))) + ' point ' + ' '.join(ONES[int(c)] for c in m.group(2)) if '.' in t and len(m.group(2)) == 1 \
            else words(int(m.group(1))) + ' ' + under100(int(m.group(2)))
    return t

def norm(text):
    text = text.lower().replace('’', "'").replace('—', ' ').replace('–', ' ')
    text = re.sub(r'(?<=\d)-(?=\d)', ' ', text)
    out = []
    for tok in re.split(r'\s+', text):
        tok = tok.strip('"“”.,;:!?()')
        if not tok: continue
        if re.search(r'\d', tok):
            dollar = tok.startswith('$')
            tok = numtok(tok.rstrip('%'))
            if dollar: tok += ' dollars'
        tok = tok.replace('-', ' ').replace("'", '')
        out += [x for x in re.split(r'\s+', tok) if x and x != 'and']
    return out

src = open('/home/user/Demo-Channel/research/VIDEO3_VO_SECTIONS.md').read()
texts = re.findall(r'```\n(.*?)\n```', src, re.S)
total_issues = 0
for i, txt in enumerate(texts, 1):
    tr = json.load(open(D + f'tr_{i:02d}.json'))
    said = ' '.join(w['w'] for w in tr)
    said = re.sub(r'(\d)\s*,\s*(\d{3})', r'\1\2', said)          # '246 ,000' -> '246000'
    said = re.sub(r'(\d)\s*,\s*(\d{3})', r'\1\2', said)
    said = re.sub(r'(\d)\s*\.\s*(\d)', r'\1.\2', said)            # '94 .5' -> '94.5'
    said = re.sub(r'%', ' percent', said)
    said = re.sub(r'\b[Ee]-?\s?(\d)\b', r'E \1', said)            # E4 -> E 4
    said = re.sub(r'\b1[Yy]\b', 'one Y', said)
    a, b = norm(txt), norm(said)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    ops = [op for op in sm.get_opcodes() if op[0] != 'equal']
    print(f'== Section {i}: script {len(a)} words, heard {len(b)}, match {sm.ratio():.3f}, differences {len(ops)}')
    for tag, i1, i2, j1, j2 in ops:
        print(f'   {tag:8s} script: {" ".join(a[max(0,i1-3):i2+3])!r}\n            heard:  {" ".join(b[max(0,j1-3):j2+3])!r}')
    total_issues += len(ops)
print('total differences', total_issues)
