#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hype_score.py — 风口真伪五指标打分

用法
----
  python hype_score.py --name "人形机器人" --penetration 2 --unit-econ 0 --capex 2 --util 1 --orders 0
  python hype_score.py --json scores.json

每项 0–2 分：
  2 = 有硬数据支持，方向正确
  1 = 有迹象但无法验证
  0 = 只有叙事

规则：订单/FID 为 0 时，总分封顶 5 分（因为前四项都容易被叙事污染）。
"""

import argparse
import json
import sys

CRITERIA = [
    ("penetration", "渗透率", "是否在 5%–30% 的陡升段"),
    ("unit_econ", "单位经济", "单客户/单台毛利是否为正"),
    ("capex", "资本开支", "capex/折旧、在建工程、设备订单"),
    ("util", "产能利用率", "行业整体开工率（<75% 为过剩）"),
    ("orders", "订单/FID", "有无中标、承购、最终投资决定"),
]


def verdict(total, orders):
    if orders == 0 and total > 5:
        total = 5
    if total >= 8 and orders >= 1:
        return "真风口 · 已进入放量期", "可以下注（技能或资本）"
    if total >= 6 and orders >= 1:
        return "真风口 · 尚未到规模化时点", "跟踪 2–4 个季度，等订单验证"
    if total >= 6 and orders == 0:
        return "疑似风口 · 缺订单验证", "只押技能，不押股权"
    if total >= 4:
        return "观察 · 证据不足", "继续收集数据，不下注"
    return "泡沫候选", "回避；除非你在这个行业里有独特信息"


def render(name, scores):
    total = sum(v for _, v in scores)
    orders = dict(scores).get("orders", 0)
    capped = min(total, 5) if orders == 0 else total
    label, action = verdict(total, orders)

    print(f"\n行业：{name or '（未命名）'}")
    print("-" * 58)
    for key, label_zh, desc in CRITERIA:
        v = dict(scores).get(key, 0)
        bar = "■" * v + "□" * (2 - v)
        print(f"  {label_zh:<6} {bar}  {v}/2   {desc}")
    print("-" * 58)
    print(f"  总分：{total}/10" + (f"（因订单为 0，封顶后 {capped}/10）" if capped != total else ""))
    print(f"  判断：{label}")
    print(f"  建议：{action}\n")
    return {"name": name, "total": total, "capped": capped, "label": label, "action": action}


def main():
    ap = argparse.ArgumentParser(description="风口五指标打分")
    ap.add_argument("--name", default="", help="行业名称")
    ap.add_argument("--penetration", type=int, choices=[0, 1, 2], default=0)
    ap.add_argument("--unit-econ", dest="unit_econ", type=int, choices=[0, 1, 2], default=0)
    ap.add_argument("--capex", type=int, choices=[0, 1, 2], default=0)
    ap.add_argument("--util", type=int, choices=[0, 1, 2], default=0)
    ap.add_argument("--orders", type=int, choices=[0, 1, 2], default=0)
    ap.add_argument("--json", help="从 JSON 读入多个行业：{\"行业名\": {\"penetration\":2, ...}}")
    args = ap.parse_args()

    if args.json:
        with open(args.json, "r", encoding="utf-8") as f:
            data = json.load(f)
        results = []
        for name, sc in data.items():
            scores = [(k, int(sc.get(k, 0))) for k, _, _ in CRITERIA]
            results.append(render(name, scores))
        ranked = sorted(results, key=lambda r: r["capped"], reverse=True)
        print("排名：")
        for i, r in enumerate(ranked, 1):
            print(f"  {i}. {r['name']:<20} {r['capped']}/10  {r['label']}")
        return

    scores = [(k, getattr(args, k)) for k, _, _ in CRITERIA]
    if sum(v for _, v in scores) == 0 and not args.name:
        ap.print_help()
        sys.exit(0)
    render(args.name, scores)


if __name__ == "__main__":
    main()
