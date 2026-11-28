# Strategy Radar

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md)

> Turn "which industry is worth entering" into three checkable numbers: a hype score, a profit-pool position, and an income distribution.

Most career advice gives you one of two things: correct platitudes, or someone else's luck. This repo gives a third option — **falsify the hype first, then find where the money actually sits, then model the income, then write a 90-day plan.** Two of those steps are runnable code. The other two are templates with the questions already written down.

## The problem

| What you usually get | Why it fails |
|---|---|
| "AI has great prospects" | True, unfalsifiable, and useless for a decision |
| "I made it, so can you" | Survivorship bias with a sample size of one |
| A 40-page industry report | Ends with "the market will reach $X trillion by 2030" |

Strategy Radar replaces all three with a process that produces a ranking **and** the conditions under which the ranking is wrong.

## Quick start

```bash
git clone https://github.com/beiduqichonghua/strategy-radar.git
cd strategy-radar

# 1) Score an industry (five criteria, 0–2 each)
python scripts/hype_score.py --name "solid-state battery" \
  --penetration 1 --unit-econ 1 --capex 2 --util 1 --orders 1

# 2) Model an income path (no dependencies)
python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

# 3) Use your own parameters
pip install -r scripts/requirements.txt
python scripts/income_model.py --profile assets/profile.example.yaml --out out/
```

## Install as an agent skill

This repo follows the **Agent Skills** convention (`SKILL.md` + YAML frontmatter), so any compatible client can load it.

| Environment | How |
|---|---|
| **DeepSeek Harness / DSH** | copy the folder into the skills directory, e.g. `resources/runtime/office-skills/strategy-radar/` |
| **Claude Code / compatible clients** | `cp -r strategy-radar ~/.claude/skills/strategy-radar` |
| **Any LLM chat** | paste `SKILL.md` into the system prompt; paste a `references/*.md` file only when it is cited |

See [INSTALL.md](INSTALL.md) for details.

## What's inside

```
strategy-radar/
├─ SKILL.md                  entry point: two modes, five principles, output rules
├─ references/               11 methodology handbooks
│  ├─ 00-method-map.md       seven institution types, eight-dimension comparison
│  ├─ 01-consulting.md       McKinsey 7-step / BCG / Bain / Big Four
│  ├─ 02-geopolitics.md      Eurasia / wargaming / GPR index / sanctions data
│  ├─ 03-macro.md            Bridgewater machine / IMF-BIS-Fed / reflexivity
│  ├─ 04-buyside-sellside.md BlackRock CMA / PIMCO / Goldman / CICC six-part
│  ├─ 05-industry-frameworks.md five forces / S-curve / supply-demand / cost curve
│  ├─ 06-quant.md            factor lineage / alpha pipeline / overfitting toolkit
│  ├─ 07-math-translation.md methodology → mathematical object, one table
│  ├─ 08-hype-filter.md      five hype indicators + four historical lessons
│  ├─ 09-value-pool.md       profit-pool analysis + picks-and-shovels logic
│  └─ 10-income-model.md     income identity, seven paths, cost of a PhD
├─ workflows/                four executable workflows
├─ assets/                  profile schema, example YAML, scorecard, report template
├─ scripts/                 income_model.py, hype_score.py
└─ tools/                   push_to_github.py (REST API, no gh CLI needed)
```

## Five principles

1. **Every analysis is information compressed into a probability distribution.** A point estimate without uncertainty is not an analysis.
2. **The value of a judgment is proportional to its distance from P&L.** Report → recommendation → position → ownership: one order of magnitude per step.
3. **Reproducible → scalable.** Anything that cannot be reproduced must be labelled "expert judgment".
4. **The profit pool is not at the end of the chain.** Irreplaceable inputs capture most of the margin; consumer brands often capture the least.
5. **Income ≈ industry gross margin × role scarcity × distance to P&L × ownership.** All four can be changed, but the order matters.

## The two runnable pieces

**Hype filter.** Five criteria scored 0–2. If the order/FID criterion is zero, the total is capped at 5 out of 10 — because the first four are easy to contaminate with narrative, while a signed contract is not.

**Income model.** A saturating curve plus discounted accumulation:

```
y(t) = start + (cap - start)(1 - e^(-t/tau)) + drift * t
cum  = sum( y(t) / (1 + r)^t )
E    = survival * P50 + (1 - survival) * fallback
```

It always reports three numbers: the year-10 median, the P10 (where you land if you fail), and the 20-year discounted total (the opportunity cost). Reporting only the median is self-deception.

## Data disclaimer

All salary, market-size and valuation figures are **2025–2026 order-of-magnitude estimates** compiled from public job postings, candidate self-reports (levels.fyi / WSO), media coverage and recruiter ranges. They are not forecasts, not investment advice, and not compensation guarantees. Real medians are usually lower than what you see online, because reporting is subject to survivorship bias. Replace the parameters with your own before drawing conclusions.

## License

MIT. See [LICENSE](LICENSE).
