#!/usr/bin/env python3
"""Check every page before you publish it.

It verifies four things:
  1. each inline SVG is valid XML;
  2. the HTML tags are balanced;
  3. every internal link points at a file that exists;
  4. no page contains a word from the forbidden list;
  5. no sentence in the prose is longer than 25 words (Simplified Technical English).

Run it from the top of the repository:  python3 check.py
"""

import glob
import os
import re
import sys
from xml.dom.minidom import parseString

FORBIDDEN = ["peaktalent", "scaler-ai-labs", "673725944529"]
TAGS = ["div", "table", "ol", "ul", "details", "figure", "li", "dl",
        "a", "nav", "header", "footer", "p", "svg", "tr", "td", "th"]
MAX_WORDS = 25

os.chdir(os.path.dirname(os.path.abspath(__file__)))
pages = ["index.html"] + sorted(glob.glob("lessons/*.html"))
problems = 0

for page in pages:
    text = open(page).read()

    for i, svg in enumerate(re.findall(r"<svg.*?</svg>", text, re.S)):
        try:
            parseString(svg)
        except Exception as error:
            print(f"{page}: svg {i} is not valid XML: {error}")
            problems += 1

    for tag in TAGS:
        opened = len(re.findall(r"<%s[ >]" % tag, text))
        closed = len(re.findall(r"</%s>" % tag, text))
        if opened != closed:
            print(f"{page}: {opened} <{tag}> against {closed} </{tag}>")
            problems += 1

    for link in re.findall(r'href="([^"#:]+\.html)"', text):
        target = os.path.normpath(os.path.join(os.path.dirname(page), link))
        if not os.path.exists(target):
            print(f"{page}: the link {link} points at no file")
            problems += 1

    for word in FORBIDDEN:
        if word in text.lower():
            print(f"{page}: it contains the forbidden word {word}")
            problems += 1

    prose = re.sub(r"<table.*?</table>", "", text, flags=re.S)
    prose = re.sub(r"<svg.*?</svg>", "", prose, flags=re.S)
    for block in re.findall(r"<(?:p|li)(?:\s[^>]*)?>(.*?)</(?:p|li)>", prose, re.S):
        line = " ".join(re.sub(r"<[^>]+>", "", block).split())
        for sentence in re.split(r"(?<=[.?!])\s+", line):
            if len(sentence.split()) > MAX_WORDS:
                print(f"{page}: {len(sentence.split())} words — {sentence[:70]}…")
                problems += 1

print("FAIL" if problems else f"{len(pages)} pages, no problem")
sys.exit(1 if problems else 0)
