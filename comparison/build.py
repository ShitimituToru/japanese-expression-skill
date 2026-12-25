#!/usr/bin/env python3
"""Build comparison/index.html from raw run files. Always shows run 1; nothing is picked or edited.
Usage: python3 comparison/build.py [run folder]"""
import html, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[1]
run = R / (sys.argv[1] if len(sys.argv) > 1 else "evals/runs/2026-12-25-pilot")
ex = "01-frame-shop"
paras = lambda t: [p.strip() for p in t.strip().splitlines() if p.strip()][1:]
def cut(ps, bell):
    i = next(i for i, p in enumerate(ps) if re.search(bell, p))
    return ps[:2], ps[i:]
def col(label, sub, ps, bell, lang):
    a, b = cut(ps, bell)
    P = lambda xs: "".join(f"<p>{html.escape(x)}</p>" for x in xs)
    return f'<article lang="{lang}"><h2>{label}</h2><p class="sub">{sub}</p>{P(a)}<p class="gap">…</p>{P(b)}<details><summary>{"全文" if lang=="ja" else "Full text"}</summary>{P(ps)}</details></article>'
en = r"(?i)bell.*door closed"
rd = lambda c: paras((run / ex / c / "run-1.md").read_text(encoding="utf-8"))
cols = [
  col("原文", "日本語", paras((R / "examples" / ex / "source.ja.md").read_text(encoding="utf-8")), "鈴が鳴って、戸が閉まった", "ja"),
  col("Without the skill", "スキルなし", rd("no-skill"), en, "en"),
  col("Skill 0.1.0", "旧版", rd("v0.1.0"), en, "en"),
  col("Skill 0.2.0", "新版", rd("v0.2.0"), en, "en"),
]
pilot = "pilot" in run.name
note = ('<p class="warn"><b>予備の実行です。</b>訳した補助役に、この企画の方針が見えていました。スキルの効果を示す比較ではありません。企画を知らない状態での結果が出たら、差し替えます。</p>' if pilot else "")
tpl = (R / "comparison/template.html").read_text(encoding="utf-8")
out = tpl.replace("<!--COLS-->", "\n".join(cols)).replace("<!--NOTE-->", note).replace("<!--RUN-->", html.escape(str(run.relative_to(R))))
(R / "comparison/index.html").write_text(out, encoding="utf-8")
