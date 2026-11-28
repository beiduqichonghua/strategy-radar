#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_package.py — 生成可提交到 Agensi / 其他 Agent Skill 市场的 zip 包

为什么要单独打包，而不是直接把仓库 zip：
  1. 市场要求「单一顶层文件夹 + SKILL.md 在该文件夹根部」
  2. .git / out / 生成的图片 不能进包
  3. tools/push_to_github.py 会读 GITHUB_TOKEN 并访问网络，
     会被安全扫描判定为「环境变量收集 + 可疑网络访问」，必须排除

用法：
  python tools/build_package.py
  python tools/build_package.py --out dist
"""

import argparse
import os
import shutil
import zipfile

# 打进包里的顶层条目（白名单，避免误带）
INCLUDE = ["SKILL.md", "README.md", "LICENSE", "INSTALL.md",
           "references", "workflows", "assets", "scripts"]

# 永远排除
EXCLUDE_DIRS = {".git", "out", "dist", "__pycache__", ".venv", "tools", ".idea", ".vscode"}
EXCLUDE_FILES = {".DS_Store", "Thumbs.db"}
EXCLUDE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".zip", ".pyc", ".exe", ".dll"}


def collect(root):
    files = []
    for top in INCLUDE:
        src = os.path.join(root, top)
        if not os.path.exists(src):
            continue
        if os.path.isfile(src):
            files.append(top)
            continue
        for dirpath, dirnames, filenames in os.walk(src):
            dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
            for name in filenames:
                if name in EXCLUDE_FILES:
                    continue
                if os.path.splitext(name)[1].lower() in EXCLUDE_EXT:
                    continue
                rel = os.path.relpath(os.path.join(dirpath, name), root).replace("\\", "/")
                files.append(rel)
    return sorted(files)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="仓库根目录")
    ap.add_argument("--out", default="dist", help="输出目录")
    ap.add_argument("--name", default="strategy-radar", help="顶层文件夹名（= 仓库名）")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    outdir = os.path.join(root, args.out)
    os.makedirs(outdir, exist_ok=True)

    files = collect(root)
    if "SKILL.md" not in files:
        raise SystemExit("找不到 SKILL.md")

    zip_path = os.path.join(outdir, f"{args.name}.zip")
    if os.path.exists(zip_path):
        os.remove(zip_path)

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            src = os.path.join(root, rel.replace("/", os.sep))
            z.write(src, arcname=f"{args.name}/{rel}")

    # 校验：单一顶层文件夹、SKILL.md 在根部
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
    tops = {n.split("/")[0] for n in names}
    ok = (tops == {args.name}) and (f"{args.name}/SKILL.md" in names)
    bad = [n for n in names if not n.startswith(args.name + "/")]

    size = os.path.getsize(zip_path)
    print(f"输出：{zip_path}")
    print(f"文件数：{len(names)}   体积：{size/1024:.1f} KB")
    print(f"顶层文件夹：{sorted(tops)}")
    print(f"结构校验：{'通过' if ok and not bad else '失败'}")
    if bad:
        print("  越界条目：", bad[:5])
    print("\n内容：")
    for n in names:
        print(f"  {n}")
    return 0 if ok and not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())
