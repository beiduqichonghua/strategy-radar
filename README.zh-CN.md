# Strategy Radar

[English](README.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md)

> 把「哪个行业值得进」变成三个可核对的数：风口分、利润池位置、收入分布。

大多数职业建议只给你两种东西：正确的废话，或者别人的运气。这个仓库给第三种——**先证伪风口，再找钱到底在哪一层，再算收入分布，最后出 90 天计划。** 其中两步是能跑的代码，另外两步是把问题写好的模板。

## 它替代什么

| 你通常会得到 | 为什么没用 |
|---|---|
| 「AI 很有前景」 | 正确、不可证伪、对决策零帮助 |
| 「我能成，你也可以」 | 样本量为 1 的幸存者偏差 |
| 40 页行业报告 | 结论是「2030 年市场将达 X 万亿」 |

Strategy Radar 用一套流程替代这三者：输出**排序**，以及**这个排序在什么情况下是错的**。

## 快速开始

```bash
git clone https://github.com/beiduqichonghua/strategy-radar.git
cd strategy-radar

# 1) 给一个行业打分（五项，各 0–2 分）
python scripts/hype_score.py --name "固态电池" \
  --penetration 1 --unit-econ 1 --capex 2 --util 1 --orders 1

# 2) 算一条收入路径（零依赖）
python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

# 3) 换成自己的参数
pip install -r scripts/requirements.txt
python scripts/income_model.py --profile assets/profile.example.yaml --out out/
```

## 作为 Agent 插件安装

本仓库遵循 **Agent Skills** 约定（`SKILL.md` + YAML frontmatter），任何兼容的客户端都能加载。

| 环境 | 做法 |
|---|---|
| **DeepSeek Harness / DSH** | 把整个目录复制到 skills 目录，如 `resources/runtime/office-skills/strategy-radar/` |
| **Claude Code / 兼容客户端** | `cp -r strategy-radar ~/.claude/skills/strategy-radar` |
| **任意 LLM 对话** | 把 `SKILL.md` 贴进系统提示词；被引用时再贴对应的 `references/*.md` |

详见 [INSTALL.md](INSTALL.md)。

## 目录

```
strategy-radar/
├─ SKILL.md                  入口：两个模式、五条原则、输出规范
├─ references/               11 册方法论手册
│  ├─ 00-method-map.md       七类机构、八维对比、五条元规律
│  ├─ 01-consulting.md       McKinsey 七步法 / BCG / Bain / 四大
│  ├─ 02-geopolitics.md      Eurasia / 兵棋 / GPR 指数 / 制裁数据
│  ├─ 03-macro.md            桥水经济机器 / IMF-BIS-Fed / 反身性
│  ├─ 04-buyside-sellside.md 买方 CMA / PIMCO / 高盛 / 中金六段式
│  ├─ 05-industry-frameworks.md 五力 / S 曲线 / 供需表 / 成本曲线
│  ├─ 06-quant.md            因子谱系 / alpha 流水线 / 过拟合三件套
│  ├─ 07-math-translation.md 方法论 → 数学对象，一张表
│  ├─ 08-hype-filter.md      风口五指标 + 四个历史教训
│  ├─ 09-value-pool.md       利润池分析 + 卖铲子逻辑
│  └─ 10-income-model.md     收入四乘数、七条路径、读博的机会成本
├─ workflows/                四个可执行流程
├─ assets/                   画像 schema、示例 YAML、打分卡、报告模板
├─ scripts/                  income_model.py、hype_score.py
└─ tools/                    push_to_github.py（走 REST API，不需要 gh CLI）
```

## 五条原则

1. **一切分析都是在把信息压缩成概率分布。** 只给点估计不给不确定性，等于没做分析。
2. **判断的价值正比于它离 P&L 的距离。** 报告 → 建议 → 仓位 → 所有权，每跨一级差一个数量级。
3. **可复现才能规模化。** 做不到可复现的，必须标注为「专家判断」。
4. **利润池不在链条末端。** 不可替代的投入品拿走大部分毛利，终端品牌往往拿得最少。
5. **收入 ≈ 行业毛利率 × 岗位稀缺性 × 离 P&L 的距离 × 所有权。** 四个因子都能改，但顺序有讲究。

## 两个能跑的东西

**风口打分。** 五项各 0–2 分。若「订单/FID」为 0，总分封顶 5/10——因为前四项都容易被叙事污染，而签约不会。

**收入建模。** 饱和增长曲线 + 折现累加：

```
y(t) = start + (cap - start)(1 - e^(-t/tau)) + drift * t
cum  = sum( y(t) / (1 + r)^t )
E    = survival * P50 + (1 - survival) * fallback
```

强制同时输出三个数：第 10 年中位、P10（失败时掉到哪）、20 年累计折现（机会成本）。只报中位数是骗自己。

## 数据说明

所有薪酬、市场规模、估值数字均为 **2025–2026 年的区间估算**，来源包括公开招聘信息、候选人自报（levels.fyi / WSO）、媒体报道与猎头口径。它们不是预测，不构成投资建议或薪酬保证。真实中位数通常低于网上看到的数字，因为上报本身就有幸存者偏差。下结论前请先换成你自己的参数。

## 许可

MIT。见 [LICENSE](LICENSE)。
