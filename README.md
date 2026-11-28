# Strategy Radar · 行业研判与职业战略工作流

> 把顶级咨询、智库、资管、卖方与量化机构的**方法论**，变成一套可以对着任何行业、任何人都能跑一遍的**决策流程**。
>
> 不是一份「职业规划鸡汤」，而是一套带脚本、带评分卡、带反证条件的工具。

## 这个仓库解决什么问题

大多数人问「我该进哪个行业」时，只能得到两种回答：一种是「AI 很有前景」这种正确的废话，另一种是某个博主的个人经验。

这个仓库提供第三种：**先把「风口」证伪，再找利润池，再算收入分布，最后出 90 天计划**。

四步全部有模板，其中两步有可运行的脚本。

## 30 秒上手

```bash
git clone <your-repo-url> strategy-radar && cd strategy-radar

# 1) 跑一遍收入模型（不需要装任何东西）
python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

# 2) 给一个行业打分（0–2 分 × 5 项）
python scripts/hype_score.py --name "人形机器人" --penetration 2 --unit-econ 0 --capex 2 --util 1 --orders 0

# 3) 用自己的参数建模（需要 pyyaml）
pip install -r scripts/requirements.txt
python scripts/income_model.py --profile assets/profile.example.yaml --out out/
```

## 作为 Agent 插件安装

本仓库遵循 **Agent Skills** 约定（`SKILL.md` + YAML frontmatter），可直接被支持该约定的 agent 加载。

| 环境 | 做法 |
|---|---|
| **DeepSeek Harness / DSH** | 把整个目录复制到 skills 目录（如 `resources/runtime/office-skills/strategy-radar/`），重启后在技能列表可见 |
| **Claude Code / 兼容 Agent Skills** | 复制到 `~/.claude/skills/strategy-radar/` 或项目的 `.claude/skills/` |
| **任意 LLM 对话** | 直接把 `SKILL.md` 全文粘进系统提示词；需要细节时再贴对应的 `references/*.md` |

详见 [INSTALL.md](INSTALL.md)。

## 目录

```
strategy-radar/
├─ SKILL.md                 插件入口（两个入口 + 五条原则 + 输出规范）
├─ references/              方法论知识库（按机构类型分册）
│  ├─ 00-method-map.md      七类机构全景 + 八维对比 + 五条元规律
│  ├─ 01-consulting.md      McKinsey 七步法 / BCG / Bain / 四大
│  ├─ 02-geopolitics.md     Eurasia / 兵棋 / GPR 指数 / 制裁数据
│  ├─ 03-macro.md           桥水经济机器 / IMF-BIS-Fed / 反身性
│  ├─ 04-buyside-sellside.md 黑石 BII / PIMCO / VCMM / 高盛 / 中金六段式
│  ├─ 05-industry-frameworks.md 五力 / S 曲线 / 供需表 / 成本曲线 / 杜邦
│  ├─ 06-quant.md           因子谱系 / alpha 流水线 / 过拟合三件套
│  ├─ 07-math-translation.md 方法论 → 数学对象 对照表
│  ├─ 08-hype-filter.md     风口五指标 + 四个历史教训
│  ├─ 09-value-pool.md      利润池分析 + 卖铲子逻辑
│  └─ 10-income-model.md    收入四乘数 + 七条路径 + 读博机会成本
├─ workflows/               四个可执行流程
│  ├─ w1-industry-scan.md   行业扫描与排序
│  ├─ w2-position-mapping.md 个人定位（能力 × 离钱距离）
│  ├─ w3-path-modeling.md   路径建模
│  └─ w4-90day-plan.md      90 天落地
├─ assets/
│  ├─ profile.schema.json   用户画像 schema
│  ├─ profile.example.yaml  建模输入示例（三条路径）
│  ├─ scorecard.md          行业打分卡（可打印）
│  └─ report-template.md    报告模板
└─ scripts/
   ├─ income_model.py       收入曲线 / 累计 / 分位数 / 出图
   ├─ hype_score.py         风口五指标打分
   └─ requirements.txt
```

## 五个核心判断

这个仓库的所有内容都建立在五条判断上。**如果其中一条你不认同，后面的工具对你就是错的。**

1. **一切分析都是在把信息压缩成概率分布。** 只给点估计不给不确定性，等于没做分析。
2. **判断的价值 ∝ 它离钱的距离。** 报告 → 建议 → 仓位 → 所有权，每跨一级差一个数量级。
3. **可复现才能规模化。** 做不到可复现的，必须标注为「专家判断」。
4. **利润池不在终端。** 不可替代的投入品拿走大部分利润，终端品牌往往最薄。
5. **收入 ≈ 行业毛利率 × 岗位稀缺性 × 离 P&L 的距离 × 所有权比例。** 四个因子都能改，但顺序有讲究。

## 两个最常用的结论

**风口判伪**：渗透率、单位经济、资本开支、产能利用率、订单/FID，五项各 0–2 分。**订单为 0 时总分封顶 5 分**——因为前四项都可以被叙事污染，只有签约不会。

**路径选择**：跑 `income_model.py`，同时看三个数——**第 10 年中位**（生活水平）、**P10**（失败时掉到哪）、**20 年累计折现**（机会成本）。只看中位数是在骗自己。

## 数据说明（重要）

- 所有薪酬、市场规模、估值数字均为 **2025–2026 年的区间估算**，来源为公开招聘信息、候选人自报（levels.fyi / WSO）、媒体报道与猎头口径。
- 它们**不是承诺**，只用于比较量级。真实中位数通常低于网上看到的数字（幸存者偏差）。
- 2026 年是量化的「抢人年」，offer 因 AI 实验室竞争而虚高，**不要把峰值当常态**。
- 脚本里的预设参数是**可替换的默认值**，请用 `--profile` 换成你自己的估计。

## 适合谁

- 正在选专业/选行业的学生（高中到研究生）
- 想从技术岗转到更接近 P&L 的岗位的工程师
- 需要快速判断一个行业「值不值得进」的求职者
- 想学习机构级分析框架、但不想读十本教科书的从业者

**不适合**：想要「标准答案」的人。这套工具的输出是**排序和反证条件**，不是「你应该去 X」。

## 许可

MIT。见 [LICENSE](LICENSE)。

---

## English

**Strategy Radar** is a reusable workflow for industry screening and career strategy, distilled from how top consulting firms, think tanks, asset managers, sell-side research and quant funds actually produce judgments.

It ships as an Agent Skill (`SKILL.md` + `references/`), plus two runnable scripts: an income-path model and a five-factor hype filter. Install it by dropping the folder into your agent's skills directory, or just read `references/` as a standalone handbook.

All figures are 2025–2026 **estimates** for order-of-magnitude comparison, not forecasts.
