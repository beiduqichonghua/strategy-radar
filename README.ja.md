# Strategy Radar

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md)

> 「どの業界に入るべきか」を、検証可能な三つの数字に変える——ハイプスコア、利益プールの位置、所得分布。

キャリア論はたいてい二種類しかありません。正しくて役に立たない一般論か、他人の幸運です。このリポジトリは第三の選択肢を用意します。**まずハイプを反証し、次にお金がどの工程に落ちているかを見つけ、所得をモデル化し、最後に 90 日プランを書く。** このうち二つは実行できるコードで、残り二つは問いがあらかじめ書かれたテンプレートです。

## 何を置き換えるか

| よくある答え | なぜ使えないか |
|---|---|
| 「AI は将来性がある」 | 正しいが反証不能で、意思決定に使えない |
| 「自分もできたのだから君にもできる」 | サンプル数 1 の生存者バイアス |
| 40 ページの業界レポート | 結論が「2030 年に市場は X 兆円」 |

Strategy Radar はこの三つを、**ランキング**と**そのランキングが間違っている条件**を同時に出すプロセスで置き換えます。

## クイックスタート

```bash
git clone https://github.com/beiduqichonghua/strategy-radar.git
cd strategy-radar

# 1) 業界を採点する（5 項目、各 0–2 点）
python scripts/hype_score.py --name "全固体電池" \
  --penetration 1 --unit-econ 1 --capex 2 --util 1 --orders 1

# 2) 所得パスを試算する（依存なし）
python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

# 3) 自分のパラメータで実行する
pip install -r scripts/requirements.txt
python scripts/income_model.py --profile assets/profile.example.yaml --out out/
```

## Agent スキルとして導入する

本リポジトリは **Agent Skills** 規約（`SKILL.md` + YAML frontmatter）に従っており、対応クライアントならそのまま読み込めます。

| 環境 | 方法 |
|---|---|
| **DeepSeek Harness / DSH** | フォルダごと skills ディレクトリへ（例：`resources/runtime/office-skills/strategy-radar/`） |
| **Claude Code / 互換クライアント** | `cp -r strategy-radar ~/.claude/skills/strategy-radar` |
| **任意の LLM チャット** | `SKILL.md` をシステムプロンプトに貼る。引用された `references/*.md` だけ後から貼る |

詳細は [INSTALL.md](INSTALL.md) を参照。

## 中身

```
strategy-radar/
├─ SKILL.md                  入口：2 モード、5 原則、出力規約
├─ references/               方法論ハンドブック 11 冊
│  ├─ 00-method-map.md       7 種類の機関、8 軸比較、5 つのメタ原則
│  ├─ 01-consulting.md       McKinsey 7 ステップ / BCG / Bain / Big4
│  ├─ 02-geopolitics.md      Eurasia / 兵棋演習 / GPR 指数 / 制裁データ
│  ├─ 03-macro.md            ブリッジウォーターの機械 / IMF-BIS-Fed / 再帰性
│  ├─ 04-buyside-sellside.md 買い手 CMA / PIMCO / ゴールドマン / CICC 六段構成
│  ├─ 05-industry-frameworks.md 5 フォース / S カーブ / 需給表 / コスト曲線
│  ├─ 06-quant.md            ファクター系譜 / アルファ工程 / 過剰適合の道具箱
│  ├─ 07-math-translation.md 方法論 → 数学的対象、一枚の表
│  ├─ 08-hype-filter.md      ハイプ 5 指標 + 4 つの歴史的教訓
│  ├─ 09-value-pool.md       利益プール分析 + シャベル売りの論理
│  └─ 10-income-model.md     所得の 4 乗数、7 つの経路、博士号の機会費用
├─ workflows/                実行可能な 4 つのワークフロー
├─ assets/                   プロフィール schema、YAML 例、採点カード、報告テンプレート
├─ scripts/                  income_model.py、hype_score.py
└─ tools/                    push_to_github.py（REST API 経由、gh CLI 不要）
```

## 五つの原則

1. **分析とは情報を確率分布に圧縮すること。** 不確実性のない点推定は分析ではない。
2. **判断の価値は P&L からの距離に比例する。** レポート → 提言 → ポジション → 所有権、一段ごとに桁が変わる。
3. **再現できて初めて規模化できる。** 再現できないものは「専門家の判断」と明記する。
4. **利益プールは川下にない。** 代替不能な投入財が粗利の大半を取り、消費者ブランドは最も少ないことが多い。
5. **所得 ≈ 業界粗利率 × 職種の希少性 × P&L からの距離 × 所有権。** 四つとも変えられるが、順序が重要。

## 実行できる二つ

**ハイプフィルター。** 5 項目を各 0–2 点で採点。注文・FID が 0 なら合計は 5/10 で頭打ち——最初の四つは物語で汚染されやすいが、契約書は汚染されないからです。

**所得モデル。** 飽和曲線＋割引累積：

```
y(t) = start + (cap - start)(1 - e^(-t/tau)) + drift * t
cum  = sum( y(t) / (1 + r)^t )
E    = survival * P50 + (1 - survival) * fallback
```

常に三つの数字を出します。10 年目の中央値、P10（失敗したときの着地点）、20 年の割引累計（機会費用）。中央値だけを報告するのは自己欺瞞です。

## データについて

給与・市場規模・評価額はすべて **2025–2026 年の桁感の推定値**で、公開求人、候補者の自己申告（levels.fyi / WSO）、報道、ヘッドハンターのレンジに基づきます。予測でも投資助言でも報酬保証でもありません。実際の中央値はネット上の数字より低いことが多い——報告自体に生存者バイアスがあるからです。結論を出す前に、パラメータを自分の値に置き換えてください。

## ライセンス

MIT。[LICENSE](LICENSE) を参照。
