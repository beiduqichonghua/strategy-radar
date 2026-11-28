#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
push_to_github.py — 在「只有 api.github.com 可达、没有 gh CLI」的环境里建仓并推送。

原理：用 Git Data API 一次性提交整棵树（blob → tree → commit → ref），
不依赖 git 的 HTTPS 传输，也不需要凭据管理器。

用法
----
  set GITHUB_TOKEN=ghp_xxx            # Windows
  export GITHUB_TOKEN=ghp_xxx         # macOS / Linux

  python tools/push_to_github.py --repo strategy-radar --description "行业研判与职业战略工作流"
  python tools/push_to_github.py --repo strategy-radar --private --dry-run

需要的 token 权限（fine-grained PAT）：
  - Repository permissions → Contents: Read and write
  - Repository permissions → Administration: Read and write（如果要新建仓库）
  或直接用经典 PAT 的 `repo` scope。
"""

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"
SKIP_DIRS = {".git", "out", "__pycache__", ".venv", "venv", ".idea", ".vscode"}
SKIP_FILES = {".DS_Store"}


def call(method, path, token, payload=None):
    url = API + path
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "strategy-radar-pusher")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=90) as f:
            body = f.read().decode("utf-8")
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        raise SystemExit(f"HTTP {e.code} on {method} {path}\n{detail}")


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name in SKIP_FILES:
                continue
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root).replace("\\", "/")
            yield rel, full


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="仓库名")
    ap.add_argument("--root", default=".", help="要上传的本地目录，默认当前目录")
    ap.add_argument("--description", default="Industry screening & career strategy workflow",
                    help="仓库描述")
    ap.add_argument("--private", action="store_true", help="设为私有仓库")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--message", default="chore: initial commit from strategy-radar", help="提交信息")
    ap.add_argument("--dry-run", action="store_true", help="只列出将要上传的文件")
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    files = sorted(iter_files(root))
    if not files:
        raise SystemExit("目录为空")
    if args.dry_run:
        for rel, _ in files:
            print(rel)
        print(f"\n共 {len(files)} 个文件，dry-run 结束")
        return

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise SystemExit("请先设置环境变量 GITHUB_TOKEN（fine-grained PAT，Contents: write）")

    me = call("GET", "/user", token)
    owner = me["login"]
    print(f"已认证：{owner}")

    # 1) 建仓（已存在则复用）
    try:
        repo = call("POST", "/user/repos", token, {
            "name": args.repo,
            "description": args.description,
            "private": bool(args.private),
            "auto_init": False,
            "has_issues": True,
            "has_wiki": False,
        })
        print(f"已创建仓库：{repo['full_name']}")
    except SystemExit as e:
        if "422" not in str(e):
            raise
        print("仓库已存在，复用")
        repo = call("GET", f"/repos/{owner}/{args.repo}", token)

    branch = repo.get("default_branch") or args.branch

    # 2) 空仓库必须先有初始提交，否则 Git Data API 会返回 409
    try:
        ref = call("GET", f"/repos/{owner}/{args.repo}/git/ref/heads/{branch}", token)
        head = ref["object"]["sha"]
        print(f"已有提交，父提交 {head[:8]}")
    except SystemExit:
        print("空仓库：先创建一个初始提交")
        call("PUT", f"/repos/{owner}/{args.repo}/contents/README.md", token, {
            "message": "chore: initialize repository",
            "content": base64.b64encode("# strategy-radar\n".encode("utf-8")).decode("ascii"),
        })
        ref = call("GET", f"/repos/{owner}/{args.repo}/git/ref/heads/{branch}", token)
        head = ref["object"]["sha"]
        print(f"初始提交 {head[:8]}")

    # 3) 上传 blob
    tree = []
    for rel, full in files:
        with open(full, "rb") as f:
            content = base64.b64encode(f.read()).decode("ascii")
        blob = call("POST", f"/repos/{owner}/{args.repo}/git/blobs", token,
                    {"content": content, "encoding": "base64"})
        tree.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        print(f"  + {rel}")

    # 4) 建树
    new_tree = call("POST", f"/repos/{owner}/{args.repo}/git/trees", token, {"tree": tree})
    print(f"tree: {new_tree['sha'][:8]}（{len(tree)} 个文件）")

    # 5) 提交
    commit = call("POST", f"/repos/{owner}/{args.repo}/git/commits", token,
                  {"message": args.message, "tree": new_tree["sha"], "parents": [head]})
    print(f"commit: {commit['sha'][:8]}")

    # 6) 移动分支
    call("PATCH", f"/repos/{owner}/{args.repo}/git/refs/heads/{branch}", token,
         {"sha": commit["sha"], "force": False})

    html = repo.get("html_url", f"https://github.com/{owner}/{args.repo}")
    print(f"\n完成 → {html}")
    print(f"分支：{branch}")


if __name__ == "__main__":
    main()
