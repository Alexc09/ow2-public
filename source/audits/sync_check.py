#!/usr/bin/env python3
"""Cross-file consistency check for the ow2 corpus. Exit 1 on any conflict.

Checks the files the user actually reads (top-level *.md) for:
  1. Stale facts: removed mechanics or superseded numbers stated anywhere.
  2. Framework vocabulary drift (Brawl/Rush, LoS, kill box, dead zone, mobility as an advantage).
  3. Ability brackets that disagree with source/audits/ability_brackets.json.
  4. Single-value facts that must be identical everywhere (see FACTS).

Usage: python3 source/audits/sync_check.py [--verbose]
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
FILES = sorted(f for f in os.listdir(ROOT) if f.endswith('.md'))
SKIP_LINE = re.compile(r'(?i)\b(removed|no longer|used to|was (?:changed|removed|reworked)|gone|pre-patch|old|formerly|deleted|retired|isn\'t|is not|not a|rather than|instead of|replaced|pre-rework|no Hack)\b')

# (label, regex, explanation). A hit on a line that also says "removed/no longer/..." is ignored.
STALE = [
    ('Pig Pen', r'\bPig Pen\b', 'Roadhog Pig Pen removed Aug 2025'),
    ('Magnetic Grenade', r'\bMagnetic Grenade\b', 'Cassidy has Flashbang'),
    ('Cleansing Grasp', r'\bCleansing Grasp\b', 'Lifeweaver ability removed'),
    ('Swift Step cleanse', r'Swift Step(?: \([^)]*\))?,? (?:also |still |can )?cleans', 'Swift Step cleanse removed 10 Feb 2026'),
    ('Halt', r'\bOrisa\'s Halt\b|\bHalt!', 'Orisa Halt removed'),
    ('Shield Generator', r'\bShield Generator\b', 'Symmetra Shield Generator removed'),
    ('Mass Rez', r'\bMass Res(?:urrect|z)\b', 'Mercy Mass Resurrect removed'),
    ('Hyper Regen 40%', r'Hyper Regeneration[^.\n]{0,40}\b40%', 'Hyper Regeneration is 30% since 2026-07-14'),
    ('D.Va 150 pilot', r'\b150[ -]?HP pilot|pilot[^.\n]{0,25}\b150\b', 'pilot D.Va is 175 HP'),
    ('D.Va 400 armor', r'D\.Va[^.\n]{0,60}\b400 armou?r|\b400 armou?r[^.\n]{0,40}D\.Va', 'D.Va mech armor 325 (unchanged since 17 Sep 2024; 8 Sep 2026 changed health 175->200 only)'),
    ('Sombra Hack', r'(?<!EMP )(?<!Life )(?<!Play )\b(?:Hacks?|Hacked|Hacking)\b(?![^.;\n]{0,40}(?:health ?packs?|packs?|turrets?|teleporters?|deployables?))(?![^.\n]{0,80}\bEMP\b)', 'Sombra Hack ability removed 6 Oct 2026 (EMP still hacks; Hotfix hacks packs/deployables)'),
    ('Virus', r'\bVirus\b', 'Sombra Virus removed 6 Oct 2026'),
    ('Opportunist', r'\bOpportunist\b', 'Sombra Opportunist removed 6 Oct 2026; passive is Conspirator'),
    ('S5 removed perks', r'\b(?:Shrapnel Launcher|Pulled Pork|Groggy|Encrypted Upload|High-Speed Bandwidth|Viral Replication)\b', 'perk removed 6 Oct 2026'),
    ('Hog alt-fire', r'(?i)(?:hog|scrap gun)[^.\n]{0,80}\balt[- ]?fire', 'Scrap Gun secondary fire removed 6 Oct 2026 (now Trash Compactor)'),
    ('Swift Strike 50', r'Swift Strike[^.\n]{0,40}\b50 (?:dmg|damage)', 'Swift Strike 60 since 6 Oct 2026'),
    ('Dragonblade 110', r'Dragonblade[^.\n]{0,50}\b110\b', 'Dragonblade 100 per swing since 6 Oct 2026'),
    ('hero count 53', r'(?i)\b53 heroes|\ball 53\b', '54 heroes since Doctrine (6 Oct 2026)'),
    ('Brawl/Rush', r'Brawl ?/ ?Rush', 'canonical term is Brawl'),
    ('LoS', r'\bLoS\b', 'canonical spelling LOS'),
    ('kill box', r'\bkill box\b', 'canonical spelling killbox'),
    ('dead zone', r'\bdead zone\b', 'canonical spelling deadzone'),
    ('mobility advantage', r'(?i)mobility (?:is|as) (?:an|the sixth|a) advantage|six advantages', 'five advantages only'),
    ('square cooldown', r'\[[0-9.]+s\b', 'brackets use round parens'),
]


def stale_hits():
    out = []
    for f in FILES:
        for n, line in enumerate(open(os.path.join(ROOT, f), encoding='utf-8'), 1):
            for label, pat, why in STALE:
                if re.search(pat, line) and not SKIP_LINE.search(line):
                    out.append(f'STALE {label}: {f}:{n}: {why}')
    return out


def bracket_conflicts():
    """An ability name followed by a timing bracket that differs from the canonical table."""
    table = json.load(open(os.path.join(ROOT, 'source/audits/ability_brackets.json'), encoding='utf-8'))
    canon = {}
    for hero, ab in table.items():
        for name, v in ab.items():
            if v.get('bracket'):
                canon.setdefault(name, set()).add(v['bracket'])
    out = []
    for f in FILES:
        text = open(os.path.join(ROOT, f), encoding='utf-8').read()
        for name, brs in canon.items():
            for m in re.finditer(r"(?<![A-Za-z]{2} )(?<![\w'’-])" + re.escape(name) + r' (\([^()]{1,120}\))', text):
                b = m.group(1)
                inner = b[1:-1]
                if not re.match(r'^(meter|fuel|[\d.]+s\b|lasts|\d+ charges)', inner):
                    continue
                if re.search(r'%|\bHP\b|damage|\d+ ?m\b', inner):
                    continue
                nums = set(re.findall(r'\d+(?:\.\d+)?', inner))
                if b in brs or any(nums <= set(re.findall(r'\d+(?:\.\d+)?', c)) for c in brs):
                    continue
                if True:
                    line = text.count('\n', 0, m.start()) + 1
                    out.append(f'BRACKET {name}: {f}:{line}: {b} != {" | ".join(sorted(brs))}')
    return out


# Facts that must hold one value across files: (label, regex capturing the value, allowed values).
FACTS = [
    ('tank ult-charge tax', r'(?i)(?:ult(?:imate)?[- ]charge|charge)[^.\n]{0,60}?\b(\d{2})%[^.\n]{0,40}(?:less|reduc|tax)|tank[^.\n]{0,40}\b(\d{2})% (?:ult|less ult)', None),
    ('DPS anti-heal', r'(?i)(?:anti-heal|healing reduction|reduced healing)[^.\n]{0,50}?(?<!\+)(?<![\d.])(\d{2})%', {'30', '15'}),
]


def fact_spread():
    out = []
    for label, pat, allowed in FACTS:
        seen = {}
        for f in FILES:
            for n, line in enumerate(open(os.path.join(ROOT, f), encoding='utf-8'), 1):
                if SKIP_LINE.search(line) or (label == 'tank ult-charge tax' and 'Tactician' in line):
                    continue
                for m in re.finditer(pat, line):
                    v = next(g for g in m.groups() if g)
                    seen.setdefault(v, []).append(f'{f}:{n}')
        if allowed is not None:
            seen = {v: w for v, w in seen.items() if v not in allowed}
            bad = bool(seen)
        else:
            bad = len(seen) > 1
        if bad:
            detail = '; '.join(f'{v}% x{len(w)} ({", ".join(w[:3])})' for v, w in sorted(seen.items()))
            out.append(f'FACT {label}: multiple values: {detail}')
    return out


def main():
    problems = stale_hits() + bracket_conflicts() + fact_spread()
    verbose = '--verbose' in sys.argv
    by = {}
    for p in problems:
        by.setdefault(p.split(':')[0], []).append(p)
    for k, v in sorted(by.items()):
        print(f'{k}: {len(v)}')
        for p in (v if verbose else v[:8]):
            print('   ', p)
    print('TOTAL', len(problems))
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
