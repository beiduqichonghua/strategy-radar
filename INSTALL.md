# 安装

三种用法，选一种即可。整个仓库没有任何运行时依赖（脚本只用标准库），额外功能才需要 `pyyaml` / `matplotlib`。

---

## 方式一：作为 Agent Skill（推荐）

本仓库遵循 **Agent Skills** 约定：一个目录 + 一个带 YAML frontmatter 的 `SKILL.md`。

```yaml
---
name: strategy-radar
version: 0.1.0
category: research
description: 用顶级机构的方法论做行业研判与职业战略……
---
```

### 方式零：SkillHub 一键安装

```bash
skillhub install strategy-radar
```

SkillHub 会把技能装进 `~/.claude/skills/`（或 `~/.cursor/skills/`），Claude Code、Cursor、WorkBuddy、QClaw 都能直接调用。没装 CLI 的话先看 https://skillhub.cn/install/skillhub.md。

### DeepSeek Harness / DSH

```powershell
# Windows（把路径换成你的安装位置）
$dst = "C:\Users\<you>\AppData\Local\Programs\DeepSeek Harness\resources\runtime\office-skills\strategy-radar"
Copy-Item -Recurse .\strategy-radar $dst
```

```bash
# macOS / Linux
cp -r strategy-radar ~/.dsh/skills/strategy-radar
```

重启应用后，在技能列表里应能看到 `strategy-radar`。

### Claude Code / 兼容 Agent Skills 的客户端

```bash
# 用户级（全局可用）
cp -r strategy-radar ~/.claude/skills/strategy-radar

# 项目级（只在这个仓库可用）
mkdir -p .claude/skills && cp -r strategy-radar .claude/skills/strategy-radar
```

### 其他 LLM 对话

把 `SKILL.md` 全文贴进系统提示词。当它引用 `references/xx.md` 时，再把对应文件贴进去——这就是「渐进披露」，不要一次全贴。

---

## 方式二：只当手册读

不需要任何安装。按这个顺序读：

1. `references/00-method-map.md` —— 建立全局
2. `workflows/w1-industry-scan.md` —— 学会判断风口
3. `references/08-hype-filter.md` + `09-value-pool.md` —— 两个最常用的工具
4. `workflows/w3-path-modeling.md` + `scripts/income_model.py` —— 学会算

其余按需。

---

## 方式三：只用脚本

```bash
python scripts/income_model.py --list-presets
python scripts/income_model.py --preset quant_us --years 20
```

要求：Python 3.8+。绘图需要 `matplotlib`，读 YAML 需要 `pyyaml`。

```bash
pip install -r scripts/requirements.txt
```

Windows 上如果图表中文显示为方块，装一个中文字体（微软雅黑/思源黑体），脚本会自动尝试。

---

## 自定义

### 改收入预设

编辑 `scripts/income_model.py` 顶部的 `PRESETS` 字典，或复制 `assets/profile.example.yaml` 改成自己的参数：

```yaml
meta:
  currency: USD_k    # 或 CNY_wan
  years: 20
  discount: 0.03
paths:
  - id: my_path
    label: "我的路径"
    start: 300
    cap: 900
    tau: 6
    drift: 20
    survival_10y: 0.5
    fallback: 150
    percentiles: [200, 400, 900, 1400, 2500]
```

### 加一本方法论

在 `references/` 下新增 `11-xxx.md`，然后在 `SKILL.md` 的「文件索引」与 `references/00-method-map.md` 的「选范式」表里各加一行。**两处都要加**，否则 agent 不会去读它。

### 换语言

`SKILL.md` 与 `references/` 都是纯 Markdown，翻译后把文件名保留即可。脚本的注释与输出为中文，改 `print` 语句即可。

---

## 常见问题

**Q：为什么没有 `gh`/CLI 依赖？**
A：这个仓库只是文件，不提供服务。脚本只用标准库。

**Q：数字准吗？**
A：不准，是量级。`README` 的「数据说明」写了原因。工具的价值在**流程**，不在具体数字。

**Q：能商用吗？**
A：MIT 许可，可以。但薪资与市场数据请自行核实后再用于对外材料。
