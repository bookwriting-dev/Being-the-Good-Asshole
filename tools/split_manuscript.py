import re, sys, os
src, outdir, guide = sys.argv[1], sys.argv[2], sys.argv[3]
raw = open(src, encoding='utf-8').read().replace('\x02','-').split('\n')
HDR = re.compile(r"THE GOOD ASSHOLE'S PLAYBOOK (TRACK \d+:.*|AUDIOBOOK PRODUCTION GUIDE|TRACK TIMING & OVERVIEW)$")
NUM = re.compile(r'\d+\.\s*$')
rawr = [x.rstrip() for x in raw]
def debris_num(i):
    if not NUM.fullmatch(rawr[i]): return False
    return any(0 <= j < len(rawr) and NUM.fullmatch(rawr[j]) for j in (i-1, i+1))
lines = []
for i, l in enumerate(raw):
    if debris_num(i): continue
    l = l.rstrip()
    m = re.search(r"THE GOOD ASSHOLE'S PLAYBOOK TRACK \d+:.*$", l)
    if m and m.start() > 0:          # header spliced onto text
        lines.append(('JOIN', l[:m.start()]))
        continue
    if HDR.match(l) or re.fullmatch(r'Page \d+', l) or re.fullmatch(r'•\s*', l):
        continue
    lines.append(('L', l))
FIX = {'once-or':'once- or'}
def fix(s):
    for a,b in FIX.items(): s = re.sub(r'\b'+re.escape(a)+r'\b', b, s)
    return s
STRUCT = re.compile(r'^(TRACK \d+$|Part (One|Two|Three|Four):|Chapter \d+:|Chapter promise:|Section \d+\.\d+:|\[CORPORATE TRANSLATION\]|\[EXERCISE\]|CALIBRATION CHECK$|🎙|Translation:|Dial (down|up) for$|Failure modes$|Afterword$|Acknowledgments$|Closing Credits$|Dedication$|Epigraph$|Opening Credits$|Introduction & Front Matter$|One\. |Two\. |Three\. |Four\. |Five\. |Six\. |Seven\. |Round (one|two|three)|Line item|Rung (one|two|three|four):|Setting \d: )')
def is_caps_header(s):
    letters = re.sub(r'[^A-Za-z]', '', s)
    return len(letters) > 6 and letters.isupper() and not s.startswith('[')
# split into tracks
tracks, cur, name = [], [], 'guide'
for kind, l in lines:
    if kind == 'L' and re.fullmatch(r'TRACK \d+', l):
        tracks.append((name, cur)); cur = []; name = l; continue
    cur.append((kind, l))
tracks.append((name, cur))
def paragraphs(items):
    out, buf = [], ''
    def flush():
        nonlocal buf
        if buf.strip(): out.append(buf.strip())
        buf = ''
    for idx, (kind, l) in enumerate(items):
        s = l.strip()
        if not s:
            if re.search(r'[.!?:”"’)]$', buf): flush()
            continue
        if kind == 'JOIN':
            buf = (buf + ' ' + s) if buf else s
            buf += '\x00'; continue
        heading = bool(STRUCT.match(s)) or is_caps_header(s)
        if heading:
            # section titles that wrap: join next short line if title has no terminal punct
            flush(); buf = s
            if s.startswith(('Section','Part','Chapter ')) and not s.startswith('Chapter promise') :
                buf += '\x01'
            elif s.startswith(('[','CALIBRATION','Dial ','Failure modes','Afterword','Acknowledgments','Closing','Dedication','Epigraph','Opening','Introduction')) or is_caps_header(s):
                flush()
            continue
        if buf.endswith('\x01'):
            nxt = s
            if len(nxt) < 60 and not re.search(r'[.!?”"]$', nxt):
                buf = buf[:-1] + ' ' + nxt; flush(); continue
            buf = buf[:-1]; flush()
        nxt_l = items[idx+1][1].strip() if idx+1 < len(items) else ''
        if (len(s) < 60 and not re.search(r'[.!?:;,”"’)\-—]$', s) and nxt_l and nxt_l[0].isupper()
                and not buf.endswith('\x00') and (not buf or re.search(r'[.!?:”"’)]$', buf))):
            flush(); out.append('\x03' + s); continue
        if buf.endswith('\x00'):
            buf = buf[:-1] + s
        else:
            buf = (buf + ' ' + s) if buf else s
        if len(s) < 72 and re.search(r'[.!?:”"’)]$', s):
            flush()
    flush()
    return [fix(p.replace('\x00','').replace('\x01','')) for p in out]
def md(paras):
    res = []
    for p in paras:
        if p.startswith('\x03'): res.append('### ' + p[1:])
        elif re.match(r'^(Section \d+\.\d+:)', p): res.append('## ' + p)
        elif re.match(r'^(Part (One|Two|Three|Four):|Chapter \d+:)', p): res.append('# ' + p)
        elif p in ('CALIBRATION CHECK',) or p.startswith(('[CORPORATE TRANSLATION]','[EXERCISE]','🎙')) or is_caps_header(p): res.append('**' + p + '**')
        elif p in ('Dial down for','Dial up for','Failure modes'): res.append('### ' + p)
        else: res.append(p)
    return '\n\n'.join(res) + '\n'
os.makedirs(outdir, exist_ok=True)
names = {1:'opening-credits',2:'introduction',17:'afterword',18:'acknowledgments',19:'closing-credits'}
for name, items in tracks:
    paras = paragraphs(items)
    if name == 'guide':
        open(guide, 'w', encoding='utf-8').write('# Audiobook Producer & Narrator Guide\n\n(Extracted from the studio narration manuscript, v1. Not narrated.)\n\n' + '\n\n'.join(paras) + '\n')
        continue
    n = int(name.split()[1])
    if n in names: slug = names[n]
    else:
        ch = n - 2
        title = next(p for p in paras if re.match(r'^(Part .*?— )?Chapter \d+:', p) or p.startswith('Chapter'))
        t = re.sub(r'^.*Chapter \d+:\s*', '', title)
        slug = 'ch%02d-' % ch + re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
    fn = os.path.join(outdir, '%02d-%s.md' % (n, slug))
    open(fn, 'w', encoding='utf-8').write('<!-- %s -->\n\n' % name + md(paras))
    print(fn, sum(len(p.split()) for p in paras))
