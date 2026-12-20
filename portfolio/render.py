"""Build the public profile from reviewed projects. Run with Python 3.10+."""
import json
from pathlib import Path
from urllib.parse import urlparse

root = Path(__file__).resolve().parent
projects = json.loads((root / 'projects.json').read_text())
seen = set()
live = 0
cards = []
for p in projects:
    name, source, demo = p['name'], p['source'], p['demo']
    key = source.rstrip('/').lower()
    if key in seen or not key.startswith('https://github.com/smeyrambekkyzy-crypto/'):
        raise ValueError('Duplicate or unknown source')
    seen.add(key)
    links = f"**[{name}]({source})**"
    if demo:
        url = urlparse(demo)
        if url.scheme != 'https' or not url.hostname or url.username or url.query:
            raise ValueError('Use a clean public HTTPS demo URL')
        live += 1
        links += f"  ·  [Live demo ↗]({demo})"
    cards.append(links + '\n\n' + p['description'])

total = len(seen)
stats = f"""<svg xmlns="http://www.w3.org/2000/svg" width="590" height="86" viewBox="0 0 590 86">
<title>{total} projects built, {live} apps live</title>
<rect width="590" height="86" rx="15" fill="#151422"/>
<path d="M302 20V66" stroke="#544c6b"/>
<g font-family="sans-serif" fill="#e3dfee" font-size="21">
<text x="95" y="51">Projects built</text><text x="398" y="51">Live apps</text>
<g font-size="39" fill="#cdb9fa" font-family="monospace"><text x="27" y="56">{total:02}</text><text x="330" y="56">{live:02}</text></g></g></svg>
"""
(root / 'assets/stats.svg').write_text(stats)
readme = """![Hi, I'm Sayana.](assets/moon.svg)

## About Me

I'm Sayana, a developer learning by building small web projects. I like working on both sides of a page, from how a card fits on a phone to how a server responds to an invalid request.

## Tech Stack

![HTML, CSS, JavaScript, React, Node.js, Vite, Git and GitHub Actions](assets/stack.svg)

## Featured Projects

""" + '\n\n'.join(cards) + f"""

## Project Statistics

![{total} projects built and {live} live apps](assets/stats.svg)

I count individual projects with public source code. Only projects with a verified public demo count as live apps. Exercises are listed separately in [DevOps Labs](https://github.com/smeyrambekkyzy-crypto/saya).

## Currently Learning

I'm practicing responsive React layouts, testing HTTP endpoints and deploying static sites with GitHub Actions.

## Contacts

[Find me on GitHub](https://github.com/smeyrambekkyzy-crypto)
"""
(root / 'README.md').write_text(readme)
