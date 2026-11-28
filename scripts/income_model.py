#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
income_model.py — 职业路径收入建模

把「选哪一行」变成一条可比曲线：中位、P10、20 年累计。

用法
----
  python income_model.py --preset quant_us --years 20
  python income_model.py --profile my_paths.yaml --years 20 --discount 0.03 --out out/
  python income_model.py --list-presets

依赖：仅标准库可运行；若装了 matplotlib 会自动出图，否则跳过。
"""

import argparse
import csv
import json
import math
import os
import sys

# ------------------------------------------------------------------
# 预设：金额单位统一为「千美元/年」（USD_k）
# 数据性质：区间估算，来源为公开招聘信息、候选人自报、媒体报道与猎头口径。
# 它不是承诺，只用于比较量级。改参数请用 --profile。
# ------------------------------------------------------------------
PRESETS = {
    "quant_us": {
        "label": "顶级量化 · 美国",
        "color": "#ff6b3d",
        "start": 430, "cap": 1050, "tau": 6, "drift": 26,
        "survival_10y": 0.50, "fallback": 200,
        "percentiles": [250, 500, 1000, 1600, 3000],
    },
    "quant_cn": {
        "label": "头部量化 · 中国（折美元）",
        "color": "#4dd0a7",
        "start": 95, "cap": 480, "tau": 6, "drift": 24,
        "survival_10y": 0.50, "fallback": 45,
        "percentiles": [40, 120, 350, 800, 2000],
    },
    "ai_research": {
        "label": "AI 研究科学家",
        "color": "#6aa9ff",
        "start": 330, "cap": 780, "tau": 7, "drift": 18,
        "survival_10y": 0.70, "fallback": 180,
        "percentiles": [200, 400, 700, 1000, 1800],
    },
    "ib": {
        "label": "投行（香港/美国）",
        "color": "#b48cff",
        "start": 185, "cap": 560, "tau": 6, "drift": 12,
        "survival_10y": 0.30, "fallback": 150,
        "percentiles": [150, 300, 550, 900, 1500],
    },
    "consulting": {
        "label": "MBB 咨询",
        "color": "#9aa4b2",
        "start": 112, "cap": 360, "tau": 6, "drift": 5,
        "survival_10y": 0.25, "fallback": 120,
        "percentiles": [120, 250, 400, 550, 900],
    },
    "bigtech": {
        "label": "大厂软件工程",
        "color": "#4da3ff",
        "start": 200, "cap": 480, "tau": 7, "drift": 8,
        "survival_10y": 0.80, "fallback": 120,
        "percentiles": [120, 220, 380, 520, 800],
    },
    "academia": {
        "label": "读博 → 教职（含读博期）",
        "color": "#e05c8a",
        "start": 38, "cap": 200, "tau": 12, "drift": 4,
        "survival_10y": 0.35, "fallback": 150,
        "percentiles": [55, 120, 180, 250, 400],
        "segments": [
            {"years": 5, "income": 38},
            {"years": 2, "income": 65},
            {"years": 13, "income_start": 145, "growth": 8},
        ],
    },
}


def sat_curve(start, cap, tau, drift, years):
    """饱和增长曲线：y(t) = start + (cap-start)(1-e^{-t/tau}) + drift*t"""
    out = []
    for t in range(years):
        y = start + (cap - start) * (1.0 - math.exp(-t / max(tau, 1e-9))) + drift * t
        out.append(y)
    return out


def segments_curve(segments, years):
    """分段常数/线性增长曲线，用于读博→博后→教职这类路径。"""
    out = []
    for seg in segments:
        n = int(seg.get("years", 0))
        if "income" in seg:
            out.extend([float(seg["income"])] * n)
        else:
            base = float(seg.get("income_start", 0))
            g = float(seg.get("growth", 0))
            out.extend([base + g * i for i in range(n)])
        if len(out) >= years:
            break
    if len(out) < years:  # 用最后一年延伸
        last = out[-1] if out else 0.0
        out.extend([last] * (years - len(out)))
    return out[:years]


def build_curve(path, years):
    if path.get("segments"):
        return segments_curve(path["segments"], years)
    return sat_curve(float(path["start"]), float(path["cap"]),
                     float(path.get("tau", 6)), float(path.get("drift", 0)), years)


def discounted_cum(curve, r):
    return sum(v / ((1.0 + r) ** i) for i, v in enumerate(curve))


def risk_adjusted(path, year_index=9):
    """风险调整期望：留存率 × 留存者收入 + (1-留存率) × 转行收入"""
    keep = float(path.get("survival_10y", 1.0))
    fallback = float(path.get("fallback", 0))
    p50 = path.get("_p50")
    if p50 is None:
        return None
    return keep * p50 + (1 - keep) * fallback


def fmt(v, unit):
    if unit == "USD_k":
        return f"{v/1000:,.2f}M" if abs(v) >= 1000 else f"{v:,.0f}k"
    return f"{v:,.0f}"


def load_yaml(path):
    try:
        import yaml  # type: ignore
    except ImportError:
        sys.exit("需要 PyYAML：pip install pyyaml（或改用 --preset）")
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    ap = argparse.ArgumentParser(description="职业路径收入建模")
    ap.add_argument("--preset", help="内置预设的 id（逗号分隔可多个）")
    ap.add_argument("--profile", help="YAML 文件，含 meta + paths")
    ap.add_argument("--years", type=int, help="模拟年数，默认取 meta 或 20")
    ap.add_argument("--discount", type=float, help="折现率，默认 0.03")
    ap.add_argument("--out", help="输出目录（写 CSV / Markdown / PNG）")
    ap.add_argument("--no-plot", action="store_true", help="不生成图表")
    ap.add_argument("--list-presets", action="store_true", help="列出所有预设")
    args = ap.parse_args()

    if args.list_presets:
        for k, v in PRESETS.items():
            print(f"{k:14s} {v['label']}")
        return

    # ---- 组装输入 ----
    if args.profile:
        cfg = load_yaml(args.profile)
        meta = cfg.get("meta", {})
        paths = cfg.get("paths", [])
        unit = meta.get("currency", "USD_k")
    elif args.preset:
        meta, unit, paths = {}, "USD_k", []
        for pid in args.preset.split(","):
            pid = pid.strip()
            if pid not in PRESETS:
                sys.exit(f"未知预设：{pid}（用 --list-presets 查看）")
            p = dict(PRESETS[pid])
            p["id"] = pid
            paths.append(p)
    else:
        ap.print_help()
        return

    years = args.years or int(meta.get("years", 20))
    r = args.discount if args.discount is not None else float(meta.get("discount", 0.03))

    # ---- 计算 ----
    rows = []
    for p in paths:
        curve = build_curve(p, years)
        cum = discounted_cum(curve, r)
        pct = p.get("percentiles")
        p["_p50"] = pct[2] if pct and len(pct) >= 5 else curve[min(9, len(curve) - 1)]
        ra = risk_adjusted(p)
        rows.append({
            "id": p.get("id", p.get("label", "?")),
            "label": p.get("label", p.get("id", "?")),
            "y0": curve[0],
            "y5": curve[min(5, len(curve) - 1)],
            "y10": curve[min(10, len(curve) - 1)],
            "y20": curve[min(20, len(curve) - 1)],
            "cum": cum,
            "p10": pct[0] if pct else None,
            "p50": pct[2] if pct else None,
            "p90": pct[4] if pct else None,
            "risk_adj": ra,
            "color": p.get("color", "#888888"),
            "curve": curve,
        })

    # ---- 控制台输出 ----
    print(f"\n{'路径':<26}{'第0年':>10}{'第5年':>10}{'第10年':>10}{'第20年':>10}{'累计':>12}")
    print("-" * 78)
    for x in rows:
        print(f"{x['label']:<26}"
              f"{fmt(x['y0'], unit):>10}{fmt(x['y5'], unit):>10}"
              f"{fmt(x['y10'], unit):>10}{fmt(x['y20'], unit):>10}"
              f"{fmt(x['cum'], unit):>12}")
    print(f"\n（{years} 年，折现率 {r:.1%}；金额单位 {unit}）")

    if any(x["p50"] is not None for x in rows):
        print(f"\n{'路径':<26}{'P10':>10}{'P50':>10}{'P90':>10}{'风险调整期望':>14}")
        print("-" * 72)
        for x in rows:
            if x["p50"] is None:
                continue
            ra = f"{fmt(x['risk_adj'], unit)}" if x["risk_adj"] else "—"
            print(f"{x['label']:<26}{fmt(x['p10'], unit):>10}"
                  f"{fmt(x['p50'], unit):>10}{fmt(x['p90'], unit):>10}{ra:>14}")

    best = max(rows, key=lambda x: x["cum"])
    print(f"\n累计收入最高：{best['label']}（{fmt(best['cum'], unit)}）")

    # ---- 落盘 ----
    if args.out:
        os.makedirs(args.out, exist_ok=True)
        csv_path = os.path.join(args.out, "income_table.csv")
        with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["path", "y0", "y5", "y10", "y20", "cum_discounted", "p10", "p50", "p90", "risk_adjusted"])
            for x in rows:
                w.writerow([x["label"], round(x["y0"], 1), round(x["y5"], 1),
                            round(x["y10"], 1), round(x["y20"], 1), round(x["cum"], 1),
                            x["p10"], x["p50"], x["p90"],
                            None if x["risk_adj"] is None else round(x["risk_adj"], 1)])
        print(f"已写出 {csv_path}")

        md = ["| 路径 | 第10年 | P10 | P50 | P90 | 累计（折现） |",
              "|---|---|---|---|---|---|"]
        for x in rows:
            md.append(f"| {x['label']} | {fmt(x['y10'], unit)} | "
                      f"{fmt(x['p10'], unit) if x['p10'] else '—'} | "
                      f"{fmt(x['p50'], unit) if x['p50'] else '—'} | "
                      f"{fmt(x['p90'], unit) if x['p90'] else '—'} | "
                      f"{fmt(x['cum'], unit)} |")
        with open(os.path.join(args.out, "income_table.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(md) + "\n")
        print(f"已写出 {os.path.join(args.out, 'income_table.md')}")

        if not args.no_plot:
            plot(rows, years, unit, args.out)


def plot(rows, years, unit, outdir):
    """双面板：左=年收入（对数），右=累计折现收入（对数）。"""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.ticker import FuncFormatter
    except ImportError:
        print("（未安装 matplotlib，跳过绘图）")
        return

    for f in ["Microsoft YaHei", "SimHei", "Noto Sans CJK SC", "PingFang SC", "DejaVu Sans"]:
        plt.rcParams["font.sans-serif"] = [f]
        break
    plt.rcParams["axes.unicode_minus"] = False

    BG, FG, GRID = "#0f1216", "#e8e6e1", "#262c34"
    plt.rcParams.update({
        "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
        "text.color": FG, "axes.labelcolor": FG,
        "xtick.color": "#a8b0bd", "ytick.color": "#a8b0bd",
        "axes.edgecolor": GRID, "grid.color": GRID, "font.size": 10.5,
    })

    fig = plt.figure(figsize=(13.2, 6.6))
    ax1 = fig.add_axes([0.065, 0.17, 0.38, 0.60])
    ax2 = fig.add_axes([0.545, 0.17, 0.38, 0.60])
    t = list(range(years))

    def tickfmt(v, _):
        if v >= 1000:
            return f"{v/1000:g}M"
        return f"{v:g}k"

    for x in rows:
        ax1.plot(t, x["curve"], lw=2.5, color=x["color"], label=x["label"],
                 solid_capstyle="round")
        cum = []
        run = 0.0
        for i, v in enumerate(x["curve"]):
            run += v / (1.03 ** i)
            cum.append(run)
        ax2.plot(t, cum, lw=2.2, color=x["color"], solid_capstyle="round")

    for ax in (ax1, ax2):
        ax.set_yscale("log")
        ax.grid(True, alpha=0.26, lw=0.7)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlabel("年数", labelpad=6)
        ax.yaxis.set_major_formatter(FuncFormatter(tickfmt))

    ax1.set_ylabel("年收入", labelpad=6)
    ax2.set_ylabel("累计收入（3% 折现）", labelpad=6)
    ax1.set_title("年收入", fontsize=12, color="#c9cdd4", loc="left")
    ax2.set_title("累计收入", fontsize=12, color="#c9cdd4", loc="left")

    handles, labels = ax1.get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=min(len(labels), 4),
               frameon=False, fontsize=10, bbox_to_anchor=(0.5, 0.035))
    fig.text(0.065, 0.94, "职业路径收入曲线", fontsize=17, fontweight="bold")
    fig.text(0.065, 0.905,
             "左：年收入；右：累计（3% 折现）。金额单位随输入。数据为区间估算，仅用于比较量级。",
             fontsize=9.5, color="#8b93a1")
    path = os.path.join(outdir, "income_curves.png")
    plt.savefig(path, dpi=160)
    plt.close()
    print(f"已写出 {path}")


if __name__ == "__main__":
    main()
