# Parse a saved YouTube search or channel-videos page into JSON lines:
# title, channel, channel_id, views, age_text, age_days, length_min, video_id
import json, re, sys

def num(s):
    if not s: return None
    s = s.replace(',', '').strip()
    m = re.match(r'([\d.]+)\s*([KMB]?)', s)
    if not m: return 0 if s.lower().startswith('no') else None
    v = float(m.group(1)); mult = {'': 1, 'K': 1e3, 'M': 1e6, 'B': 1e9}[m.group(2)]
    return int(v * mult)

def age_days(t):
    if not t: return None
    m = re.search(r'(\d+)\s*(seconds?|minutes?|hours?|days?|weeks?|months?|years?|mo|min|hr|yr|s|m|h|d|w|y)\b', t)
    if not m: return None
    n = int(m.group(1)); u = m.group(2)
    if u.startswith('mo'): k = 30
    elif u.startswith('min') or u == 'm': k = 1/1440
    elif u.startswith('s'): k = 1/86400
    elif u.startswith('h'): k = 1/24
    elif u.startswith('d'): k = 1
    elif u.startswith('w'): k = 7
    elif u.startswith('y'): k = 365
    else: return None
    return n * k

def length_min(t):
    if not t: return None
    p = [int(x) for x in t.split(':') if x.isdigit()]
    if not p: return None
    s = 0
    for x in p: s = s * 60 + x
    return round(s / 60, 1)

def records(html, default_channel=None, default_cid=None):
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', html, re.S)
    if not m: return []
    d = json.loads(m.group(1)); out = []
    def walk(o):
        if isinstance(o, dict):
            if 'videoRenderer' in o:
                v = o['videoRenderer']
                runs = (v.get('ownerText') or v.get('longBylineText') or {}).get('runs') or [{}]
                cid = runs[0].get('navigationEndpoint', {}).get('browseEndpoint', {}).get('browseId', default_cid)
                vc = (v.get('viewCountText') or {}).get('simpleText') or ''.join(r.get('text', '') for r in (v.get('viewCountText') or {}).get('runs', []))
                pt = (v.get('publishedTimeText') or {}).get('simpleText', '')
                out.append(dict(title=''.join(r.get('text', '') for r in v.get('title', {}).get('runs', [])),
                                channel=runs[0].get('text', default_channel), channel_id=cid,
                                views=num(vc.split(' ')[0]) if vc else None, age_text=pt, age_days=age_days(pt),
                                length_min=length_min((v.get('lengthText') or {}).get('simpleText')), video_id=v.get('videoId')))
                return
            if 'lockupViewModel' in o:
                lv = o['lockupViewModel']
                if lv.get('contentType') not in (None, 'LOCKUP_CONTENT_TYPE_VIDEO'): return
                md = lv.get('metadata', {}).get('lockupMetadataViewModel', {})
                title = md.get('title', {}).get('content', '')
                parts = []; labels = []
                for r in md.get('metadata', {}).get('contentMetadataViewModel', {}).get('metadataRows', []):
                    for p in r.get('metadataParts', []):
                        parts.append(p.get('text', {}).get('content', '')); labels.append(p.get('accessibilityLabel', '') or '')
                views = next((num(t.split(' ')[0]) for t, l in zip(parts, labels) if 'view' in t or 'view' in l), None)
                age = next((t for t in parts if 'ago' in t), '')
                ch = next((t for t, l in zip(parts, labels) if 'view' not in t and 'view' not in l and 'ago' not in t), default_channel)
                ln = None
                for ov in lv.get('contentImage', {}).get('thumbnailViewModel', {}).get('overlays', []):
                    for b in ov.get('thumbnailBottomOverlayViewModel', {}).get('badges', []):
                        t = b.get('thumbnailBadgeViewModel', {}).get('text', '')
                        if ':' in t: ln = length_min(t)
                if title:
                    out.append(dict(title=title, channel=ch, channel_id=default_cid, views=views, age_text=age,
                                    age_days=age_days(age), length_min=ln, video_id=lv.get('contentId')))
                return
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(d)
    return out

if __name__ == '__main__':
    html = open(sys.argv[1], encoding='utf-8', errors='ignore').read()
    for r in records(html, *(sys.argv[2:4] if len(sys.argv) > 3 else [None, None])):
        print(json.dumps(r))
