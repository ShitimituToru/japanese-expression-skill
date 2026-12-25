#!/usr/bin/env python3
"""Turn the runner page's saved rows into a run folder and a blind scoring sheet.

Usage: python3 -I evals/import_runner.py rows.json evals/runs/<new folder>
rows.json is a list (or one JSON object per line) of the page's documents.
Writes the raw text unedited, blind.md (reader answers in random order, no
version names) and key.json (which answer is which; open it after scoring).
"""
import json, pathlib, random, sys

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
text = src.read_text(encoding="utf-8").strip()
rows = json.loads(text) if text.startswith("[") else [json.loads(l) for l in text.splitlines() if l.strip()]
rows = [r.get("data", r) for r in rows]
root = pathlib.Path(__file__).resolve().parents[1]
example = {"s" + d.name.split("-")[0]: d.name for d in (root / "examples").iterdir() if d.is_dir()}
cond = {"none": "no-skill", "v010": "v0.1.0", "v020": "v0.2.0"}
if out.exists():
    sys.exit(f"{out} already exists; past results are never overwritten")
rows.sort(key=lambda r: (r["scene"], r["cond"], r["run"]))
for r in rows:
    d = out / example[r["scene"]] / cond[r["cond"]]
    d.mkdir(parents=True, exist_ok=True)
    (d / f"run-{r['run']}.md").write_text(r["english"], encoding="utf-8")
    (d / f"run-{r['run']}-reader.md").write_text(r["answer"], encoding="utf-8")
meta = [{k: v for k, v in r.items() if k not in ("english", "answer")} for r in rows]
(out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
order = rows[:]
random.shuffle(order)
blind, key = ["# Reader answers, shuffled\n\nScore each 0, 1 or 2 with docs/judging.md before opening key.json.\n"], {}
for i, r in enumerate(order, 1):
    blind.append(f"## {i:02d} ({example[r['scene']]})\n\n{r['answer'].strip()}\n\nScore: \n")
    key[f"{i:02d}"] = f"{example[r['scene']]}/{cond[r['cond']]}/run-{r['run']}"
(out / "blind.md").write_text("\n".join(blind), encoding="utf-8")
(out / "key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
print(f"{len(rows)} rows written to {out}")
