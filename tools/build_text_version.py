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
    '<details class="charter-ai-text">\n'
    '<summary><span>Read the full People’s Charter on AI as text</span><i aria-hidden="true"></i></summary>\n'
    f'<div class="charter-ai-text-in">\n{body}\n</div>\n'
    "</details>\n"
)
open(out, "w", encoding="utf-8").write(block)
print(f"{len(block):,} characters; {block.count('<h4>')} proposals")

# the whole thing as one Webflow Code Embed: the designed page in its frame, the text under it
EMBED_HEAD = """<div class="charter-ai-embed">
<iframe id="charter-ai" src="https://yazash123.github.io/charter-on-ai/" title="The People's Charter on AI"></iframe>
"""
EMBED_TAIL = """</div>
<style>
.charter-ai-embed { background: #252329; color: #fff; padding-top: 80px; }
.charter-ai-embed iframe { display: block; width: 100%; height: calc(100vh - 80px); border: 0; }
.charter-ai-text { max-width: 1320px; margin: 0 auto; padding: 0 clamp(16px, 3vw, 32px); }
.charter-ai-text summary { list-style: none; display: flex; align-items: center; justify-content: space-between; gap: 16px;
  padding: 20px 0 22px; border-top: 2px solid #fff; cursor: pointer;
  font: 600 13px/1.4 Bbbpoppinstn, Poppins, system-ui, sans-serif; letter-spacing: .04em; text-transform: uppercase; color: #fff; }
.charter-ai-text summary::-webkit-details-marker { display: none; }
.charter-ai-text summary:hover, .charter-ai-text summary:focus-visible { color: #f0e060; }
.charter-ai-text summary:focus-visible { outline: 2px solid #f0e060; outline-offset: 4px; }
.charter-ai-text summary i { position: relative; flex: 0 0 auto; width: 16px; height: 16px; }
.charter-ai-text summary i::before, .charter-ai-text summary i::after { content: ""; position: absolute; left: 0; top: 7px; width: 16px; height: 2px; background: currentColor; transition: transform .3s ease; }
.charter-ai-text summary i::after { transform: rotate(90deg); }
.charter-ai-text[open] summary i::after { transform: rotate(0); }
.charter-ai-text-in { max-width: 46em; padding: 8px 0 72px; font: 400 16px/1.6 Bbbpoppinstn, Poppins, system-ui, sans-serif; color: rgba(255,255,255,.9); }
.charter-ai-text-in h2, .charter-ai-text-in h3 { font-family: Adelphe, Georgia, serif; font-weight: 600; color: #fff; letter-spacing: 0; text-transform: none; }
.charter-ai-text-in h2 { font-size: 36px; line-height: 1.15; margin: 8px 0 16px; }
.charter-ai-text-in h3 { font-size: 26px; line-height: 1.2; margin: 52px 0 8px; padding-top: 18px; border-top: 1px solid rgba(255,255,255,.35); }
.charter-ai-text-in h4 { font: 700 16px/1.4 Bbbpoppinstn, Poppins, system-ui, sans-serif; color: #f0e060; margin: 28px 0 6px; letter-spacing: 0; text-transform: none; }
.charter-ai-text-in p { margin: 0 0 8px; font-size: 16px; line-height: 1.6; color: inherit; }
.charter-ai-text-in h4 + p + p { font-size: 13.5px; line-height: 1.5; color: rgba(255,255,255,.7); }
</style>
<script>
(function () {
  var f = document.getElementById('charter-ai'), nav = document.querySelector('.navbar');
  function fit() {
    var h = nav ? nav.getBoundingClientRect().height : 80;
    f.parentNode.style.paddingTop = h + 'px';
    f.style.height = (window.innerHeight - h) + 'px';
  }
  fit(); window.addEventListener('resize', fit);
})();
</script>
"""
embed = EMBED_HEAD + block + EMBED_TAIL
embed_out = out.replace("text-version", "webflow-embed")
open(embed_out, "w", encoding="utf-8").write(embed)
print(f"{embed_out}: {len(embed):,} characters (Webflow limit 50,000)")
