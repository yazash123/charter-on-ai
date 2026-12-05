"""Build a plain-HTML text version of the charter page, for pasting into Webflow
beside the iframe so search engines and scrapers can read every result.

Usage: python3 tools/build_text_version.py index.html text-version.html
Reads the page as published (saved wording edits applied) and writes semantic HTML.
"""
import html as H
import json
import re
import sys

from bs4 import BeautifulSoup

src, out = sys.argv[1], sys.argv[2]
soup = BeautifulSoup(open(src, encoding="utf-8").read(), "html.parser")
main = soup.find("main")

# apply the wording edits the page saved inside itself
edits = json.loads(soup.find("script", id="edits").string or "{}")
for el in main.select("[data-k]"):
    k = el["data-k"]
    if k in edits:
        el.string = edits[k]

ACRONYMS = {"ai": "AI", "nhs": "NHS", "aisi": "AISI", "uk": "UK"}


def title_case(s):
    """Titles are shown in capitals on the page; give them plain sentence case here."""
    words = [ACRONYMS.get(w.lower(), w.lower()) for w in s.split()]
    out = " ".join(words)
    for name in PROPER:
        out = re.sub(re.escape(name), name, out, flags=re.I)
    return out[:1].upper() + out[1:]


# names that keep their capitals inside a sentence-case title
PROPER = ["AI Safety and Security Act", "AI Convention", "AI Wealth Fund"]


def txt(el):
    return re.sub(r"\s+", " ", el.get_text(" ", strip=True)).replace(" ,", ",").strip()


def e(s):
    return H.escape(s, quote=False)


parts = []
lead = txt(main.select_one('[data-k="lead"]'))
call = txt(main.select_one(".call"))
parts.append("<h2>The People’s Charter on AI</h2>")
parts.append(f"<p>{e(lead)}</p>")
parts.append(f"<p>{e(call)}:</p>")

aside_head, aside_paras = "", []
for item in main.select(".track > *"):
    cls = item.get("class", [])
    if "aside" in cls:
        # on the page the aside's heading runs straight on into the next banner's ("We also call on them" … "to begin work to")
        aside_head = txt(item.find("h2"))
        aside_paras = [txt(p) for p in item.find_all("p") if txt(p)]
        continue
    if "banner" not in cls:
        continue
    heading = txt(item.select_one(".b-head h2"))
    if aside_head:
        heading = f"{aside_head} {heading}:"
        aside_head = ""
    heading = heading[:1].upper() + heading[1:]
    parts.append(f"<h3>{e(heading)}</h3>")
    for p in aside_paras:
        parts.append(f"<p>{e(p)}</p>")
    aside_paras = []
    for row in item.select(".row"):
        brick = row.select_one(".brick")
        panel = row.select_one(".panel")
        title = title_case(txt(brick.select_one(".bt")))
        result = txt(panel.select_one(".res"))          # e.g. "94% of members agreed" (+ "of those who were sure")
        full = txt(panel.select_one(".full"))
        caps = [txt(s) for s in panel.select(".caps > span")]
        voters = txt(panel.select_one(".meta"))
        note = panel.select_one(".note")
        fav = " One of the members’ favourite demands." if "is-fav" in brick.get("class", []) else ""
        result = re.sub(r"agreed (\d+%)", r"agreed; \1", result)
        parts.append(f"<h4>{e(title)}: {e(result)}</h4>")
        parts.append(f"<p>{e(full)}</p>")
        line = ", ".join(caps) + f". {voters}." + fav
        if note:
            line += " " + txt(note)
        parts.append(f"<p>{e(line)}</p>")

body = "\n".join(parts)
block = (
    '<details class="charter-text">\n'
    "<summary>Read the full People’s Charter on AI as text</summary>\n"
    f"{body}\n"
    "</details>\n"
)
open(out, "w", encoding="utf-8").write(block)
print(f"{len(block):,} characters; {block.count('<h4>')} proposals")
