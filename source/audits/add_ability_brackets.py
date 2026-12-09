#!/usr/bin/env python3
"""Insert (cooldown, duration) brackets after ability mentions in counters.md and ow_tips_v2.md.

Usage: bracket.py [--write] [--sample N]
Reads canon_all.json (hero -> ability -> {bracket, aliases, ambiguous}).
Dry-run by default: writes *.bracketed.md into this folder and prints stats + a sample.
"""
import collections, json, os, random, re, sys

D = os.path.dirname(os.path.abspath(__file__)) + '/'
R = os.path.abspath(os.path.join(D, '..', '..')) + '/'
C = json.load(open(D + 'ability_brackets.json'))
HEROES = list(C)
HERO_RE = re.compile(r'(?<![\w.])(' + '|'.join(re.escape(h) for h in sorted(HEROES, key=len, reverse=True)) + r')(?![\w])')

# Aliases that are ordinary words or shared across heroes: never bracketed on their own.
GENERIC = {'barrier', 'shield', 'shields', 'wall', 'block', 'slam', 'dash', 'mine', 'mines', 'turret', 'turrets',
           'grenade', 'nade', 'flight', 'orb', 'rush', 'teleport', 'tp', 'blade', 'roll', 'boop', 'dart', 'grapple',
           'adaptive', 'cage', 'meteor', 'punch', 'beam', 'bubble', 'form', 'hook', 'stomp', 'bomb', 'boost',
           'charge', 'leap', 'spin', 'rock', 'claw', 'trans', 'matrix', 'amp', 'lamp', 'field', 'ring', 'wave',
           'tree', 'fade', 'rally', 'chain', 'flash', 'jump', 'stance', 'pack', 'drone', 'sleep', 'burrow',
           'recall', 'blink', 'hack', 'overload', 'evade', 'execution', 'assault', 'artillery', 'deflect',
           'missiles', 'breather', 'cardiac', 'nemesis', 'overdrive', 'vortex', 'kasa', 'suzu', 'discord',
           'harmony', 'stim', 'visor', 'helix', 'wraith', 'siphon', 'drill', 'omnic',
           'beat', 'bike', 'blaze', 'cleanse', 'coach', 'coal', 'concussive', 'crystal', 'doll', 'dragons',
           'glide', 'guard', 'immortality', 'infra', 'javelin', 'molten', 'override', 'packs', 'petal',
           'platform', 'pull', 'rage', 'regen', 'seed', 'shatter', 'shout', 'slice', 'slide', 'sonic', 'spree',
           'step', 'surge', 'tether', 'tidal', 'tire', 'tracking', 'trap', 'tremor', 'whip', 'whirlwind',
           'window', 'array', 'disruptor', 'repeater', 'revival', 'sanctuary', 'kitsune', 'gracie', 'cryo',
           'blossom', 'grip', 'grasp', 'graviton', 'katashiro', 'kekkai', 'torpedo', 'frag', 'dyna', 'sticky', 'stickies'}

# Full ability names that are also common words: only bracket inside that hero's own section
# or when that hero is named in the same bullet.
RISKY_FULL = {'Block', 'Roll', 'Flight', 'Charge', 'Recall', 'Blink', 'Hack', 'Overload', 'Burrow', 'Leap',
              'Rally', 'Fade', 'Evade', 'Execution', 'Reconfigure', 'Deflect', 'Boosters', 'Minefield'}

entries = []  # (text, owner, bracket, needs_context)
owners = collections.defaultdict(set)
for h, ab in C.items():
    for name, v in ab.items():
        br = v.get('bracket')
        if not br:
            continue
        cands = [name] + [a for a in v.get('aliases', []) if a != name]
        for t in cands:
            if t != name and (t.lower() in GENERIC or len(t) < 4 or t[0].islower()):
                continue
            owners[t].add(h)
            entries.append((t, h, br))
entries = [(t, h, br, (t in RISKY_FULL) or len(owners[t]) > 1) for t, h, br in entries]
entries.sort(key=lambda e: -len(e[0]))
PAT = {t: re.compile(r'(?<![\w\-\'’])' + re.escape(t) + r'(?![\w\-\'’])') for t, _, _, _ in entries}

TIMING = re.compile(r'^\s*\(([^()]{1,120})\)')
SENT_START = re.compile(r'(^|[.:!?(\[*"“/-]|\*\*|\d\))\s*$')


def pure_timing(c):
    return bool(re.match(r'^(meter|fuel|[\d.]+s\b|lasts|[\d]+ charges|no cooldown)', c)) and not re.search(
        r'%|\bHP\b|damage|\d+ ?m\b|m/s', c)


def part_of_longer_name(line, s, e):
    # Next word capitalised (e.g. "Concussive Force", "Helix Shields"), unless it's a hero or sentence start.
    nxt = re.match(r' ([A-Z][\w’\']+)', line[e:])
    if nxt and not HERO_RE.match(nxt.group(1)) and nxt.group(1) not in {'I', 'A'}:
        return True
    # Previous word capitalised and not a hero name and not at sentence start (e.g. "Hovering Barrier").
    prv = re.search(r'([A-Z][\w’\']+) $', line[:s])
    if prv:
        before = line[:prv.start()]
        word = re.sub(r"[’']s$", '', prv.group(1))
        if not HERO_RE.fullmatch(word) and not SENT_START.search(before):
            return True
    return False


def process(text, sec_re):
    out, stats, log = [], collections.Counter(), []
    cur = None
    for line in text.split('\n'):
        mh = re.match(sec_re, line)
        if mh:
            cur = mh.group(1).strip()
            out.append(line)
            continue
        if line.startswith('#') or not line.strip() or line.lstrip().startswith('|'):
            out.append(line)
            continue
        prot = [(m.start(), m.end()) for m in re.finditer(r'"[^"\n]*"|“[^”]*”|`[^`]*`|\]\([^)]*\)|\[[^\]]*\]\(', line)]
        ctx = set(HERO_RE.findall(line)) | ({cur} if cur else set())
        taken, ins = [], []
        for t, owner, br, needs in entries:
            for m in PAT[t].finditer(line):
                s, e = m.start(), m.end()
                if any(a <= s < b for a, b in prot) or any(not (e <= a or s >= b) for a, b in taken):
                    continue
                if needs:
                    own = owners[t]
                    if cur in own:
                        pick = cur
                    elif len(own & ctx) == 1:
                        pick = next(iter(own & ctx))
                    else:
                        stats['skip_ctx'] += 1
                        continue
                    if pick != owner:
                        continue
                if line[e:e + 2] in ("'s", "’s"):
                    stats['skip_possessive'] += 1
                    taken.append((s, e))
                    continue
                if part_of_longer_name(line, s, e):
                    stats['skip_longer_name'] += 1
                    taken.append((s, e))
                    continue
                mt = TIMING.match(line[e:])
                if not mt and re.match(r'\s*\(', line[e:]):
                    stats['skip_has_paren'] += 1
                    taken.append((s, e))
                    continue
                if mt:
                    c = mt.group(1)
                    if re.search(r'\d+(\.\d+)?s\b|meter|lasts|charges', c):
                        if pure_timing(c) and '(' + c + ')' != br:
                            ins.append((e, e + mt.end(), ' ' + br))
                            log.append((t, '(' + c + ')', br))
                            stats['normalised'] += 1
                        else:
                            stats['kept_existing'] += 1
                        taken.append((s, e + mt.end()))
                        continue
                    stats['skip_has_paren'] += 1
                    taken.append((s, e))
                    continue
                ins.append((e, e, ' ' + br))
                taken.append((s, e))
                stats['inserted'] += 1
        for s, e, t in sorted(ins, reverse=True):
            line = line[:s] + t + line[e:]
        out.append(line)
    return '\n'.join(out), stats, log


def main():
    write = '--write' in sys.argv
    n = int(sys.argv[sys.argv.index('--sample') + 1]) if '--sample' in sys.argv else 0
    jobs = [('counters.md', r'^## \[([^\]]+)\]'), ('ow_tips_v2.md', r'^### ([^(\n]+?) \(\[Counter\]')]
    for fn, sec in jobs:
        src = open(R + fn).read()
        new, st, log = process(src, sec)
        print(fn, dict(st))
        print('  normalised:', collections.Counter((a, b, c) for a, b, c in log).most_common(12))
        pass
        if write:
            open(R + fn, 'w').write(new)
        if n:
            a, b = src.split('\n'), new.split('\n')
            ch = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
            random.seed(7)
            for i in random.sample(ch, min(n, len(ch))):
                print('   >', b[i][:600])


if __name__ == '__main__':
    main()
