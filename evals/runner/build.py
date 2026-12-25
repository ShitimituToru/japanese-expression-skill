#!/usr/bin/env python3
"""Put the scenes, skill versions and prompts into the runner page.
Usage: python3 evals/runner/build.py > evals/runner/index.html"""
import json, pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
rd = lambda p: (R / p).read_text(encoding="utf-8").strip()
strip = lambda s: re.sub(r"^---\n.*?\n---\n", "", s, flags=re.S).strip()
scenes = [(d.name.split("-")[0], d) for d in sorted((R / "examples").iterdir()) if d.is_dir()]
data = {
  "setup": "2026-12-25.1",
  "scenes": [{"id": "s" + i, "title": rd(d / "source.ja.md").splitlines()[0].lstrip("# "), "ja": rd(d / "source.ja.md")} for i, d in scenes],
  "conds": [{"id": "none", "label": "スキルなし", "skill": ""},
            {"id": "v010", "label": "0.1版", "skill": strip(rd("skills/versions/v0.1.0/SKILL.md"))},
            {"id": "v020", "label": "0.2版", "skill": strip(rd("skills/versions/v0.2.0/SKILL.md"))}],
  "prompts": {"noSkill": rd("evals/prompts/translate-no-skill.txt"), "withSkill": rd("evals/prompts/translate-with-skill.txt"), "reader": rd("evals/prompts/reader.txt")},
}
print(rd("evals/runner/template.html").replace("/*DATA*/", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")))
