# 上架文案与检查表

> 同一份技能，两个市场的写法不同：**SkillHub 重中文搜索与 TRACE 评测，Agensi 重英文触发与安全扫描**。下面是两份可直接复制的文案，以及一张对齐两者的检查表。

---

## 一、SkillHub 版（中文，优先）

### 标题（≤30 字，含搜索关键词）

```
Strategy Radar · 行业研判与职业路径决策
```

### 一句话简介（≤60 字）

```
给一个行业五项打分判断风口真伪，拆出利润池在哪一环，再算三条职业路径的收入分布。两个脚本可直接运行。
```

### 详细描述

```markdown
## 它解决什么问题

问「这个行业值不值得进」时，通常只能得到两种回答：正确的废话，或者别人的运气。
这个技能给第三种：一套可以跑一遍的流程，最后落在三张表上——风口分、利润池位置、收入分布。

## 三个能力

1. **风口真伪打分**：渗透率、单位经济、资本开支、产能利用率、订单/FID，五项各 0–2 分。
   订单为 0 时总分封顶 5 分——前四项都能被叙事污染，签约不能。
2. **利润池定位**：六步拆解产业链，找出毛利最高、卡点最深的那一环，而不是问「市场多大」。
3. **收入路径建模**：给任意职业路径四个参数，输出年收入曲线、P10/P50/P90、20 年折现累计。
   读博的机会成本会变成一个数字，而不是一种感觉。

## 适合谁

- 正在选专业、选行业的学生
- 想从技术岗转向更接近业务的工程师
- 需要快速判断某个赛道值不值得投入四年的从业者

## 怎么用

说一句话就会触发，例如：
- 「帮我判断固态电池这个行业值不值得进」
- 「人形机器人是风口还是泡沫」
- 「读博和直接工作，20 年差多少钱」

也可以直接用脚本：

    python scripts/hype_score.py --name "固态电池" \
      --penetration 1 --unit-econ 1 --capex 2 --util 1 --orders 1

    python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

## 包含什么

- SKILL.md：两个入口、五条原则、输出规范
- references/：11 册方法论手册（麦肯锡七步法、GPR 指数构造、桥水债务周期、因子模型、利润池、收入恒等式等）
- workflows/：行业扫描 → 个人定位 → 路径建模 → 90 天计划
- assets/：画像 schema、示例 YAML、可打印打分卡、报告模板
- scripts/：hype_score.py、income_model.py（仅用标准库）

## 安全与权限

- 不联网，不发起任何网络请求
- 不读取环境变量与凭据文件
- 只写用户指定目录（默认 out/）
- 无密钥、无混淆代码、无远程脚本下载

## 限制

- 所有薪酬与市场数字是 2025–2026 年的区间估算，用于比较量级，不是预测
- 不收集数据、不给「你应该去 X」的单一答案
- 中文内容为主，界面与触发词中英双语

MIT 许可，源码：github.com/beiduqichonghua/strategy-radar
```

### 分类

| 平台分类体系 | 选择 |
|---|---|
| SkillHub 8 大分类 | **搜索研究**（次选：办公协同） |
| 腾讯 ADP 12 类场景 | **经营管理**（次选：搜索与获取） |

### 标签

```
行业研究, 职业规划, 决策分析, 风口判断, 利润池, 收入建模, 方法论, 麦肯锡, 桥水, 量化入门
```

### 版本与更新说明（首次上架）

```
v0.1.0 · 首次发布
- 11 册方法论手册、4 个工作流、2 个可运行脚本
- 中英双语 README，7 种语言版本见 GitHub
```

---

## 二、Agensi 版（English）

### Title

```
Strategy Radar — Industry & Career Decision Engine
```

### Short description

```
Score whether an industry is real, find where the profit pool sits, and model income across career paths — with two runnable scripts.
```

### Full description

```markdown
Most career and industry advice gives you one of two things: correct platitudes, or someone else's luck.

Strategy Radar gives a third option — a repeatable decision process with two runnable scripts.

**What it does**

1. **Hype filter.** Score any industry on five criteria (penetration, unit economics, capex, capacity utilisation, signed orders). With no signed orders, the total is capped at 5/10 — the first four are easy to contaminate with narrative, a contract is not.
2. **Profit-pool mapping.** A six-step method to find which link in the chain keeps the margin, instead of asking "how big is the market".
3. **Income modelling.** Four parameters per career path give a curve, a P10/P50/P90 spread, and a 20-year discounted total — so the opportunity cost of a PhD becomes a number instead of a vibe.
4. **Methodology library.** Eleven handbooks on how consulting firms, think tanks, asset managers, sell-side research and quant funds actually produce judgments, plus a table that turns each method into a mathematical object.

**What's inside**

- `SKILL.md` — two modes, five principles, output rules
- `references/` — 11 handbooks
- `workflows/` — industry scan → positioning → path modelling → 90-day plan
- `assets/` — profile schema, example YAML, printable scorecard, report template
- `scripts/` — `hype_score.py`, `income_model.py` (standard library only)

**Security**

No network access, no environment variables, no credentials, no remote scripts. Writes only to a user-specified output directory.

**Honest limits**

Figures are 2025–2026 order-of-magnitude estimates, not forecasts. It does not collect data and does not give a single "you should do X" answer — it gives rankings plus the conditions under which the ranking is wrong.

MIT licensed. Source: github.com/beiduqichonghua/strategy-radar
```

### Tags

```
career, strategy, industry-analysis, decision-making, research, finance, methodology, career-planning
```

---

## 三、上架前检查表（对齐 TRACE 与 Agensi 8 项）

| 维度 | 检查项 | 本包状态 |
|---|---|---|
| **T** Trust | 无联网 / 无环境变量 / 无密钥 / 无混淆 / 最小权限 | ✅ 包内零命中 |
| **T** Trust | 中文可用、中文文档完整 | ✅ 主体中文 |
| **R** Reliability | 脚本在无第三方库时仍可运行 | ✅ 仅标准库；matplotlib/pyyaml 可选 |
| **R** Reliability | 边界输入有明确报错 | ✅ 缺参回落到 `--help`，未知预设退出并提示 |
| **A** Adaptability | 触发条件写清、能力边界写清 | ✅ SKILL.md「何时用」表 |
| **A** Adaptability | 输入输出规范明确 | ✅ 输出三件套 + 验收标准 |
| **C** Convention | 渐进式披露（SKILL.md → references） | ✅ |
| **C** Convention | 限制说明完整、示例充分 | ✅ SKILL.md「已知限制」+ 本文示例 |
| **E** Effectiveness | 能说明「有技能 vs 无技能」的差异 | ✅ 见下方对照 |
| Agensi | 单一顶层文件夹 + SKILL.md 在根部 | ✅ `build_package.py` 校验 |
| Agensi | frontmatter 合法、含 name 与 description | ✅ 另含 version/category/platforms |

### Effectiveness 对照（用于回答「它到底带来什么」）

同一个问题——「人形机器人值不值得进」：

| | 不使用技能 | 使用技能 |
|---|---|---|
| 输出 | 「前景广阔但商业化早期」 | 五项打分 5/10，逐项列出依据，指出订单为 0 所以封顶 |
| 可复核 | 否 | 是（每项分可被质疑和修改） |
| 可行动 | 否 | 是（结论：观察，不下注） |

差异不在「说了什么」，在**结论能不能被反驳**。

---

## 四、上架步骤

### SkillHub

```bash
skillhub login
skillhub init --name strategy-radar --category research
skillhub push
skillhub publish
```

或在网页端发布：填名称/描述/分类/标签 → 上传 `dist/strategy-radar.zip` → 提交，等三线审核（内容合规 / 科恩实验室 / 云鼎实验室）通过后自动上架。

### Agensi

Dashboard → Settings → 开 Creator Mode → Creator Dashboard → Submit a Skill → 上传 zip → 价格选 Free → 填文案 → 提交，等 8 项扫描 + AI 复核（24–48 小时）。

---

## 五、两个市场的关键差异

| | SkillHub | Agensi |
|---|---|---|
| 分发方式 | CLI 安装到 `~/.claude/skills/`，本地留文件 | MCP 按需加载，**不留文件** |
| 审核 | 三线并行（合规 + 漏洞 + 模型安全） | 8 项自动扫描 + AI 复核 |
| 质量体系 | TRACE 五维评测 + 月度 TOP10 | 评价 + 安全徽章 |
| 支付 | SkillPay / 微信支付 | Stripe / USDC |
| 语言 | 中文优先，中文语义搜索 | 英文优先 |
| 对卖家的意义 | 上榜比搜索更重要 | listing 页面是唯一销售材料 |

**结论**：同一份包，两个市场都能用，但文案要分开写——SkillHub 要中文关键词与场景描述，Agensi 要英文触发短语与「不做什么」。
