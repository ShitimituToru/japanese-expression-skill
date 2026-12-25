# 日本語表現の英訳スキル（仮称）

日本語の小説で、呼び方が変わる一瞬に物語が動く。その一瞬を、日本語を知らない人にも英語のまま味わってもらうためのスキルと、その確かめ方です。

*A translation skill for carrying Japanese forms of address (-san, -chan, bare names, family-to-given-name switches) into natural English, so that a reader with no Japanese sees the relationship move at the same moment, with nothing explained. Early draft. Whether it helps is not yet verified.*

> **いまの状態（2026-12-25）**：第一段階の試作中です。名前は仮です。**スキルに効果があるかは、まだ確かめられていません。**

## 30秒で見る

`comparison/index.html` を開くと、同じ場面の原文・スキルなし・旧版・新版が並びます。

## スキルの中身

`skills/japanese-address-to-english/SKILL.md`（0.2.0）がすることは5つです。

1. **記録する**：訳す前に、誰が誰を、いつ、誰の前で、どう呼ぶかを表にします。変わらない呼び方も書きます。
2. **出来事を見つける**：変わる、戻らない、一度だけ、一人だけ変えない、の4つです。
3. **形をひとつに決める**：日本語の形ひとつに、英語の形ひとつ。作品の途中で変えません。
4. **訳す**：出来事のある二人の間では、英語なら you で済む所でも呼び方を残します。ほかは普通の英語にします。原文が言わないことは足しません。
5. **確かめる**：表と照らし、説明の書き足しを探し、英語だけを見た人に1問だけ聞きます。

## 使い方

`skills/japanese-address-to-english/` のフォルダを、使っているAIのスキル置き場に入れます。スキルの仕組みがないAIなら、`SKILL.md` の中身を指示に貼り、原文を渡します。特定のアカウントやAPIキーは要りません。

## 確かめ直す

1. `evals/prompts/` の3つの指示文を、企画を知らない新しい会話で使います。英訳と読み手は別の会話にします。
2. Claudeのアカウントがあれば、`evals/runner/index.html` を自分のアーティファクトにして、ボタンで回せます。
3. 結果は `python3 -I evals/import_runner.py` で記録と採点用紙にし、`docs/judging.md` で点を付けます。

## 分かったこと、まだのこと

- 予備の実行では、**スキルなしでも肝心の呼びかけは残りました**。差が出たのは、変わる前の呼び方の抜けと、形のばらつきです。
- 予備の実行は、訳した側に企画の方針が見えていました。効果の証拠には使えません。詳しくは `evals/runs/2026-12-25-pilot/README.md` にあります。
- 英語の読者が気づくかは**未確認**です。

## どこに何があるか

| 場所 | 中身 |
|---|---|
| `docs/plan.md` | 段階、進む条件、役割、版の残し方 |
| `docs/judging.md` | 良し悪しの決め方 |
| `examples/` | 書き下ろしの4場面と、呼び方の記録 |
| `skills/` | スキルの今の版と過去の版 |
| `evals/` | 指示文、実行の道具、手直しなしの出力 |

作例と英訳はAI（Claude）が書きました。実在の作品の人物や文章は使っていません。

## ライセンス

MIT License です。`LICENSE` を見てください。
