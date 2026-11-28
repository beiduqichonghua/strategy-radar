# Changelog

## v0.1.0 — 2026-11

首个公开版本。

### 新增
- `SKILL.md`：两个入口（生产研究 / 个人决策）、五条底层原则、输出规范与反模式。
- `references/`：11 册方法论知识库，覆盖战略咨询、地缘政治、宏观、买卖方、行业框架、量化、数学翻译、风口判伪、利润池、收入模型。
- `workflows/`：四个可执行流程（行业扫描 / 定位 / 路径建模 / 90 天计划）。
- `assets/`：用户画像 schema、建模输入示例、行业打分卡、报告模板。
- `scripts/income_model.py`：七条路径预设 + 自定义 YAML + 折现累计 + 分位数 + 双面板图表。
- `scripts/hype_score.py`：风口五指标打分与排序。
- `tools/push_to_github.py`：无需 gh CLI，通过 REST API 建仓并推送（受限网络环境用）。

### 已知限制
- 所有薪酬与市场数字为 2025–2026 年区间估算，非实时数据。
- 图表需要 matplotlib；无 matplotlib 时自动跳过绘图，不报错。
- 插件的技能加载依赖宿主对 Agent Skills 约定的支持。

### 下一步
- [ ] 增加 `references/11-emerging-tech.md`（AI / 机器人 / BCI / 义体 / 前沿硬科技的产业经济学）
- [ ] `income_model.py` 支持从 CSV 读入自定义分布
- [ ] 英文版 references
