# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML>=6,<7"]
# ///
"`brain_index.py [BRAIN]`: rebuild BRAIN/index.md from the notes' frontmatter, and print each problem found. Prints nothing when the brain is valid."

import argparse, re, sys
from datetime import date
from pathlib import Path

import yaml

PLAN_STATES, LIVE = {'ready', 'open', 'done', 'dropped'}, {'open', 'ready'}
TICKET_STATES = {'ready', 'in-progress', 'blocked', 'done'}
FIELDS = {
    'Memory': {'description': str, 'tags': list, 'reviewed': date},
    'Plan': {'description': str, 'state': str, 'created': date, 'owner': str, 'repos': list},
    'Ticket': {'description': str, 'state': str, 'spec': str, 'blocked-by': list}}


def read(path):
    "The frontmatter dict and body of note `path`; the dict is empty when the frontmatter is missing or invalid"
    m = re.match(r'---\n(.*?)\n---\n(.*)', text := path.read_text(encoding='utf-8'), re.S)
    try: meta = yaml.safe_load(m[1]) if m else {}
    except yaml.YAMLError: meta = {}
    return (meta if isinstance(meta, dict) else {}), m[2] if m else text


def links(text):
    "Targets of the wikilinks in `text`, leaving out code"
    text = re.sub(r'```.*?```|`[^`\n]*`', '', text, flags=re.S)
    return [t.split('|')[0].split('#')[0].strip() for t in re.findall(r'\[\[([^\]]+)\]\]', text)]


def target(root, link): return next((p for p in (root/f'{link}.md', root/link) if link and p.is_file()), None)


def kind(rel):
    "The type a file at `rel` must have, or None when its place in the brain is wrong"
    p = rel.parts
    if p[0] == 'memories' and len(p) == 3: return 'Memory'
    if p[0] == 'plans' and len(p) == 3 and p[2] == 'spec.md': return 'Plan'
    if p[0] == 'plans' and len(p) == 4 and p[2] == 'tickets': return 'Ticket'


def problems(root, notes):
    names = {}
    for path, (meta, body) in notes.items():
        rel, want = path.relative_to(root), kind(path.relative_to(root))
        if not want:
            yield f'{rel}: move it to memories/<area>/<topic>.md, plans/<slug>/spec.md or plans/<slug>/tickets/<NN>-<slug>.md'
            continue
        if meta.get('type') != want: yield f'{rel}: `type` must be {want}'
        for k, t in FIELDS[want].items():
            if not isinstance(v := meta.get(k), t) or (t is str and not v.strip()): yield f'{rel}: `{k}` must be a {t.__name__}'
        if '\n' in str(meta.get('description', '')).strip(): yield f'{rel}: `description` must be one line'
        fields = [l for v in meta.values() for x in (v if isinstance(v, list) else [v]) if isinstance(x, str) for l in links(x)]
        for l in fields + links(body):
            if not target(root, l): yield f'{rel}: [[{l}]] points nowhere'
        if want == 'Memory':
            if path.stem in names: yield f'{rel}: shares its name with {names[path.stem]}'
            names[path.stem] = rel
        else:
            states = PLAN_STATES if want == 'Plan' else TICKET_STATES
            if meta.get('state') not in states: yield f'{rel}: `state` must be one of {", ".join(sorted(states))}'
        if want == 'Ticket':
            spec = path.parent.parent/'spec.md'
            if [target(root, l) for l in links(str(meta.get('spec', '')))] != [spec]: yield f'{rel}: `spec` must link to {spec.relative_to(root)}'
            if spec not in notes or path not in [target(root, l) for l in links(notes[spec][1])]: yield f'{rel}: list it in {spec.relative_to(root)}'


def index(root, notes):
    "The text of index.md: every memory by area, then the live plans"
    areas, plans = {}, []
    for path, (meta, _) in notes.items():
        rel, desc = path.relative_to(root), str(meta.get('description', '')).strip()
        line = f'- [[{rel.with_suffix("").as_posix()}]]: '
        if kind(rel) == 'Memory': areas.setdefault(rel.parts[1], []).append(line + desc)
        elif kind(rel) == 'Plan' and meta.get('state') in LIVE: plans.append(f'{line}{meta["state"]}. {desc}')
    sections = [(a.replace('-', ' ').capitalize(), ls) for a, ls in areas.items()] + ([('Plans', plans)] if plans else [])
    return '\n\n'.join(['# Brain'] + [f'## {h}\n\n' + '\n'.join(ls) for h, ls in sections]) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('brain', nargs='?', type=Path, default='brain', help='the brain folder (default: brain)')
    root = ap.parse_args().brain
    if not root.is_dir(): sys.exit(f'{root} is not a folder')
    notes = {p: read(p) for d in ('memories', 'plans') for p in sorted((root/d).rglob('*.md'))}
    out, text = root/'index.md', index(root, notes)
    if not out.exists() or out.read_text(encoding='utf-8') != text: out.write_text(text, encoding='utf-8')
    for p in problems(root, notes): print(p)


if __name__ == '__main__': main()
