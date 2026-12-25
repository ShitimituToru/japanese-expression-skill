#!/usr/bin/env python3
"""Count how many forms of address from the source survive in each English version.

Usage: python3 -I evals/check_forms.py evals/runs/<run folder>
Reads <run>/<example>/<condition>/run-N.md. Counts only words inside double quotes.
It says whether a form is on the page. It cannot say whether a reader notices anything.
"""
import json, pathlib, re, sys

root = pathlib.Path(sys.argv[1])
forms = json.loads((pathlib.Path(__file__).parent / "forms.json").read_text(encoding="utf-8"))
rows = []
for f in sorted(root.glob("*/*/run-*.md")):
    if not re.fullmatch(r"run-\d+", f.stem):  # skip notes and reader answers
        continue
    example, cond = f.parts[-3], f.parts[-2]
    said = " | ".join(re.findall(r'[“"]([^”"]*)[”"]', f.read_text(encoding="utf-8")))
    total = same = kept = 0
    lost = []
    for ja, spec in forms[example].items():
        s = min(len(re.findall(spec["same"], said)), spec["n"])
        a = min(len(re.findall(spec["any"], said)), spec["n"])
        total += spec["n"]; same += s; kept += a
        if a < spec["n"]:
            lost.append(f"{ja}-{spec['n'] - a}")
    rows.append((example, cond, f.stem, total, kept, same, " ".join(lost)))
print("example,condition,run,in_source,still_called,same_form,lost")
for r in rows:
    print(",".join(map(str, r)))
print()
agg = {}
for e, c, _, t, k, s, _ in rows:
    x = agg.setdefault((e, c), [0, 0, 0]); x[0] += t; x[1] += k; x[2] += s
for (e, c), (t, k, s) in agg.items():
    print(f"# {e} {c}: still called {k}/{t}, same form {s}/{t}")
