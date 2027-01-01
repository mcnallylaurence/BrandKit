#!/usr/bin/env python3
"""Check a carousel's HTML, then save each slide as a picture for Instagram.

    pip install playwright && playwright install chromium          (once)
    python3 templates/export.py posts/blue-dress/blue-dress.html             saves png/1-cover.png and so on, next to the file
    python3 templates/export.py posts/blue-dress/blue-dress.html --check     only checks, saves nothing
    python3 templates/export.py posts/blue-dress/blue-dress.html --scale 2   twice the size, 2160 x 2700

It finds [brackets] left in, missing photos, text that runs over, a wrong slide count,
and words Ladybird never uses. All editing happens in the HTML. Never edit the pictures.
"""
import argparse, json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

RULES = json.loads((Path(__file__).parent.parent / "social" / "rules.json").read_text(encoding="utf-8"))

LOOK = r"""slide => {
  const out = [], O = slide.getBoundingClientRect(), at = b => ({ l: b.left - O.left, r: b.right - O.left, t: b.top - O.top, b: b.bottom - O.top });
  const ink = e => { const r = document.createRange(); r.selectNodeContents(e); const q = [...r.getClientRects()].filter(b => b.width > 1).map(at); if (!q.length) return null;
    return { l: Math.min(...q.map(b => b.l)), r: Math.max(...q.map(b => b.r)), t: Math.min(...q.map(b => b.t)), b: Math.max(...q.map(b => b.b)) }; };
  const all = q => [...slide.querySelectorAll(q)];
  const text = all('[data-field]').map(e => ({ n: e.dataset.field, k: ink(e), s: parseFloat(getComputedStyle(e).fontSize) })).filter(x => x.k);
  // line boxes are taller than the letters, so trim them before looking for collisions
  for (const x of text) { const h = x.s * .16; x.k.t += h; x.k.b -= h; }
  for (const x of text) if (x.k.r > 1036 || x.k.l < 44 || x.k.b > 1306 || x.k.t < 40) out.push(x.n + ' runs off the slide. Shorten it.');
  const blocks = [...text, ...all('.photo, .swipe, .count, .line').map(e => ({ n: e.matches('.photo') ? 'photo ' + e.dataset.photo : 'the bottom row', k: at(e.getBoundingClientRect()) }))];
  for (let i = 0; i < text.length; i++) for (let j = i + 1; j < blocks.length; j++) { const a = text[i].k, b = blocks[j].k;
    if (Math.min(a.r, b.r) - Math.max(a.l, b.l) > 2 && Math.min(a.b, b.b) - Math.max(a.t, b.t) > 2) out.push(text[i].n + ' runs into ' + blocks[j].n + '. Shorten it.'); }
  for (const e of all('.photo')) {
    if (e.getAttribute('src').startsWith('data:image/svg')) out.push('photo ' + e.dataset.photo + ' is still the placeholder.');
    else if (!e.complete || !e.naturalWidth) out.push('photo ' + e.dataset.photo + ' not found: ' + e.getAttribute('src'));
    else if (!e.alt || /your photo goes here/i.test(e.alt)) out.push('photo ' + e.dataset.photo + ' needs alt text.'); }
  return { kind: slide.dataset.slide, problems: [...new Set(out)], text: slide.innerText + ' ' + all('img').map(e => e.alt).join(' ') };
}"""


def words(text):
    bad = [f'"{w}" is not a Ladybird word. See usage/voice.md.' for w in RULES["voice"]["neverUse"]
           if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", text, re.I)]
    if re.search("[\u2013\u2014]", text):
        bad.append("no long dashes. Use a period, a comma, or a hyphen.")
    if re.search(r"\[[^\]]*\]", text):
        bad.append("there is still text in [brackets].")
    return bad


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file"); p.add_argument("--check", action="store_true"); p.add_argument("--scale", type=int, default=1, choices=(1, 2, 3))
    a = p.parse_args(); f = Path(a.file).resolve(); bad = 0
    with sync_playwright() as pw:
        chrome = os.environ.get("CHROME_PATH")
        b = pw.chromium.launch(executable_path=chrome) if chrome else pw.chromium.launch()
        g = b.new_page(viewport={"width": 1160, "height": 1430}, device_scale_factor=a.scale)
        g.goto(f.as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(200)
        slides = g.query_selector_all("main > .slide"); total = len(slides)
        of = re.search(r"<main[^>]*--of:\s*(\d+)", f.read_text(encoding="utf-8"))
        for i, s in enumerate(slides, 1):
            r = s.evaluate(LOOK); say = r["problems"] + words(r["text"])
            if i == 1 and (not of or int(of[1]) != total):
                say.append(f"there are {total} slides, so the main tag should say --of: {total}.")
            if i == total and RULES["slogan"] not in r["text"]:
                say.append("the last slide needs the web address and the slogan.")
            bad += len(say); print(f"{i}. {r['kind']}: " + ("ok" if not say else ""))
            for x in say:
                print("   - " + x)
            if not a.check:
                out = f.parent / "png"; out.mkdir(exist_ok=True); s.screenshot(path=str(out / f"{i}-{r['kind']}.png"))
        b.close()
    print("\nReady to post." if not bad else f"\n{bad} thing{'s' if bad != 1 else ''} to fix in the HTML before this is posted.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
