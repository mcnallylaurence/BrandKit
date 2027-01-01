#!/usr/bin/env python3
"""Fill in a video graphic, check the words, and save it as a see-through video to lay over your footage.

    python3 video/make.py hook line1="How far ahead should" line2="you set a wedding date?" -o title.mov
    python3 video/make.py loc place="Dunluce, County Antrim" --seconds 3 -o dunluce.mov
    python3 video/make.py hook line1="Just engaged?" paper=green -o title.mov
    python3 video/make.py checklist items='[[0, "Tell your people"], [3, "Set a number"], [7, "Pick a season"]]' --seconds 12 -o list.mov
    python3 video/make.py callout title="Give it a year" --html callout.html          only the page, to look at in a browser

Needs Node 22.19 or newer. The first run downloads HyperFrames, the tool that turns the page into a video.
What each graphic takes is in video/fields.json. The LEA video pipeline fills these same templates by itself.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
FIELDS = json.loads((HERE / "fields.json").read_text(encoding="utf-8"))["graphics"]
NEVER = json.loads((HERE.parent / "social" / "rules.json").read_text(encoding="utf-8"))["voice"]["neverUse"]
ENGINE = "hyperframes@0.10.46"


def check(kind, values):
    spec, out = FIELDS[kind]["fields"], []
    for name, rule in spec.items():
        if name not in values and not rule.get("optional"): out.append(f"{name} is missing: {rule['put']}")
    for name, value in values.items():
        if name == "paper":
            if value not in ("cream", "green", "pink"): out.append("paper is cream, green or pink")
            continue
        if name not in spec: out.append(f"{kind} has no field called {name}. It takes: {', '.join(spec)}"); continue
        for text in ([row[-1] for row in value] if isinstance(value, list) else [value]):
            most = spec[name]["letters"]
            if len(text) > most: out.append(f'"{text}" is {len(text)} letters. {name} takes {most}. Shorten it.')
            if re.search(r"[\u2013\u2014]", text): out.append(f'"{text}" has a long dash. Use a hyphen or rewrite it.')
            out += [f'"{w}" is not a Ladybird word. See usage/voice.md.' for w in NEVER if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", text, re.I)]
    return out


def fill(kind, values, seconds):
    page = (HERE / "templates" / f"{kind}.html").read_text(encoding="utf-8")
    v = {k.upper(): str(x).strip() for k, x in values.items() if not isinstance(x, list)}
    if "items" in values: v["ITEMS_JSON"] = json.dumps([{"t": t, "text": x} for t, x in values["items"]], ensure_ascii=False)
    if "lines" in values: v["LINES_JSON"] = json.dumps([{"t": a, "end": b, "text": x} for a, b, x in values["lines"]], ensure_ascii=False)
    v.update(DURATION=f"{seconds:.3f}", OUT=f"{max(0.5, seconds - 0.30):.3f}", LEA_CSS=(HERE / "templates" / "_lea_style.css").read_text(encoding="utf-8"))
    v.setdefault("TOP", "122")
    return re.sub(r"\{\{(\w+)\}\}", lambda m: v.get(m.group(1), ""), page)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("kind", choices=FIELDS); p.add_argument("fields", nargs="*", metavar='name="text"')
    p.add_argument("--seconds", type=float); p.add_argument("-o", "--out", default=None); p.add_argument("--html")
    p.add_argument("--anyway", action="store_true", help="make it even if the check finds something")
    a = p.parse_args()
    values = dict(f.split("=", 1) for f in a.fields)
    for k in ("items", "lines"):
        if k in values: values[k] = json.loads(values[k])
    problems = check(a.kind, values)
    for x in problems: print("  Fix:", x)
    if problems and not a.anyway: sys.exit(1)
    usual = FIELDS[a.kind]["seconds"]
    seconds = a.seconds or (usual if isinstance(usual, (int, float)) else sys.exit("Say how long it stays up, like --seconds 12"))
    html = fill(a.kind, values, seconds)
    if a.html: Path(a.html).write_text(html, encoding="utf-8"); print("Saved", a.html); return
    out = Path(a.out or f"{a.kind}.mov").resolve()
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / "compositions").mkdir(); (d / "index.html").write_text(html, encoding="utf-8"); (d / "compositions" / "graphic.html").write_text(html, encoding="utf-8")
        (d / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}))
        subprocess.run([shutil.which("npx") or "npx", "--yes", ENGINE, "render", "-c", "compositions/graphic.html", "--format", "mov", "-o", str(out)], cwd=d, check=True, env=dict(os.environ, HYPERFRAMES_SKIP_SKILLS="1"))
    print("Saved", out)


if __name__ == "__main__":
    main()
