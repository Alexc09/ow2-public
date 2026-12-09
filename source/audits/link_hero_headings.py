#!/usr/bin/env python3
"""Cross-link hero headings between ow_tips_v2.md and counters.md (idempotent).

ow_tips_v2.md:  ### Reinhardt ([Counter](counters.md#reinhardt))
counters.md:    ## [Reinhardt](ow_tips_v2.md#reinhardt-counter)
Also rewrites every inbound link to an ow_tips_v2 hero anchor, since its heading text changed.
Run after any splice into counters.md. Prints broken links in both files (GitHub anchor rules)."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
TIPS, CTR = ROOT / 'ow_tips_v2.md', ROOT / 'counters.md'

def plain(h):  # heading text as rendered: strip link syntax
    return re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', h).strip()

def slug(h):  # GitHub anchor
    s = plain(h).lower()
    s = re.sub(r'[^\w\- ]', '', s)
    return s.replace(' ', '-')

def anchors(text):
    seen, out = {}, set()
    for m in re.finditer(r'^#{1,6}\s+(.+?)\s*$', text, re.M):
        a = slug(m.group(1))
        n = seen.get(a, 0); seen[a] = n + 1
        out.add(a if n == 0 else f'{a}-{n}')
    return out

ctr = CTR.read_text()
ctr_heroes = [plain(m.group(1)) for m in re.finditer(r'^## (.+?)\s*$', ctr, re.M)]
ctr_heroes = [h for h in ctr_heroes if h != 'Contents']
tips = TIPS.read_text()

# 1. ow_tips_v2 hero headings
remap = {}
def fix_tip(m):
    name = plain(re.sub(r'\s*\(\[Counter\]\([^)]*\)\)\s*$', '', m.group(1)))
    if name not in ctr_heroes:
        return m.group(0)
    head = f'{name} ([Counter](counters.md#{slug(name)}))'
    remap[slug(name)] = slug(head)
    return '### ' + head
tips = re.sub(r'^### (.+?)\s*$', fix_tip, tips, flags=re.M)
missing = set(ctr_heroes) - {k for k in ctr_heroes if slug(k) in remap}
# 2. inbound links to old tips anchors (inside tips itself and from counters)
def relink(text, prefix):
    return re.sub(r'\]\(' + re.escape(prefix) + r'#([^)]+)\)',
                  lambda m: f']({prefix}#{remap.get(m.group(1), m.group(1))})', text)
tips = relink(tips, '')
ctr = relink(ctr, 'ow_tips_v2.md')
# 3. counters.md hero headings
def fix_ctr(m):
    name = plain(m.group(1))
    if name == 'Contents' or slug(name) not in remap:
        return m.group(0)
    return f'## [{name}](ow_tips_v2.md#{remap[slug(name)]})'
ctr = re.sub(r'^## (.+?)\s*$', fix_ctr, ctr, flags=re.M)

if '--dry' not in sys.argv:
    TIPS.write_text(tips); CTR.write_text(ctr)
print(f'linked {len(remap)} heroes; counters heroes without a tips section: {sorted(missing) or "none"}')

# 4. link check
A = {'': None, 'ow_tips_v2.md': anchors(tips), 'counters.md': anchors(ctr)}
for fname, text in (('ow_tips_v2.md', tips), ('counters.md', ctr)):
    bad = []
    for m in re.finditer(r'\]\(((?:ow_tips_v2|counters)\.md)?#([^)]+)\)', text):
        target = m.group(1) or fname
        if m.group(2) not in A[target]:
            bad.append(f'{target}#{m.group(2)}')
    print(f'{fname}: {len(bad)} broken anchor links', sorted(set(bad))[:20])
