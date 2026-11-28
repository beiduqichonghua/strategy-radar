#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_lite.py — 打包 SkillHub 引流版（lite）

与 build_package.py 的区别：
  - 源目录是 lite/，只有 SKILL.md + README.md
  - 需要把 {{FULL_VERSION_URL}} 替换成真实链接（SkillPay 商品页）
  - 输出 strategy-radar-lite.zip

用法：
  python tools/build_lite.py --link "https://skillhub.cn/skills/xxx"
  python tools/build_lite.py --link "..." --out dist
"""

import argparse
import os
import re
import zipfile

PLACEHOLDER = "{{FULL_VERSION_URL}}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="仓库根目录")
    ap.add_argument("--out", default="dist", help="输出目录")
    ap.add_argument("--name", default="strategy-radar-lite", help="顶层文件夹名")
    ap.add_argument("--link", default="", help="完整版购买链接（SkillPay 商品页）")
    ap.add_argument("--sendbox", action="store_true", help="生成一个可预览的占位链接版本")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    src = os.path.join(root, "lite")
    if not os.path.isdir(src):
        raise SystemExit("找不到 lite/ 目录")

    link = args.link.strip()
    if not link:
        if args.sendbox:
            link = "https://skillhub.cn/（上架后把这里换成完整版商品链接）"
        else:
            raise SystemExit(
                "必须提供 --link（完整版在 SkillPay 的商品页 URL）。\n"
                "占位符留在包里 = 买家点不动 = 白引流。"
            )
    if not re.match(r"^https?://", link):
        raise SystemExit("--link 必须以 http:// 或 https:// 开头")

    outdir = os.path.join(root, args.out)
    os.makedirs(outdir, exist_ok=True)
    zip_path = os.path.join(outdir, f"{args.name}.zip")
    if os.path.exists(zip_path):
        os.remove(zip_path)

    files = []
    for name in sorted(os.listdir(src)):
        fp = os.path.join(src, name)
        if os.path.isfile(fp):
            files.append(name)

    replaced = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for name in files:
            with open(os.path.join(src, name), "r", encoding="utf-8") as f:
                text = f.read()
            if PLACEHOLDER in text:
                replaced += text.count(PLACEHOLDER)
                text = text.replace(PLACEHOLDER, link)
            z.writestr(f"{args.name}/{name}", text.encode("utf-8"))

    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
        skill = z.read(f"{args.name}/SKILL.md").decode("utf-8")

    tops = {n.split("/")[0] for n in names}
    ok = tops == {args.name} and f"{args.name}/SKILL.md" in names
    leftover = PLACEHOLDER in skill

    print(f"输出：{zip_path}")
    print(f"文件数：{len(names)}   体积：{os.path.getsize(zip_path)/1024:.1f} KB")
    print(f"链接替换：{replaced} 处 → {link}")
    print(f"结构校验：{'通过' if ok else '失败'}")
    print(f"占位符残留：{'有（不能上架）' if leftover else '无'}")
    return 0 if ok and not leftover else 1


if __name__ == "__main__":
    raise SystemExit(main())
