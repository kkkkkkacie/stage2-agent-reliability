---
pretty_name: Stage 2 Agent Reliability — Version Evidence
language:
- en
- zh
license: cc-by-4.0
tags:
- synthetic
- agent-evaluation
---

# Stage 2 · Agent Reliability / 长程 Agent 可靠性

[Research series / 研究系列：001 → 002 → 003](RESEARCH-SERIES.md)

**v1.0.0 · kkkkkkacie · Public research manuscript and synthetic artifact, not peer reviewed.**

[中文论文](paper/paper.zh.md) · [English manuscript](paper/paper.en.md) · [实验协议 / Protocol](protocol/protocol.md) · [复现与字段 / Reproduction and schema](docs/reproducibility.md)

## 中文

研究完成验证、失效定位和修复范围。结题主实验用 24 个留出合成模板，192 条主轨迹；另有 960 条检查顺序敏感性轨迹，不是独立样本。提供可信版本证据后，两类故障完整定位由 7/48 升至 48/48，平均 VPR 由 86.05% 升至 100%。未证明节省操作、减少不必要返工或通过 5 个百分点误报护栏。历史实验仅作背景，未与结题数据合并。

## English

This artifact studies completion verification, failure localization, and repair scope. The final study uses 24 held-out synthetic templates, 192 primary traces and 960 order-sensitivity traces on the same templates. Verified provenance versions improved exact localization from 7/48 to 48/48 and mean VPR from 86.05% to 100%. This does not establish a cost saving, a reduction in unnecessary rework, the five-point false-alarm guardrail, or open-world LLM performance.

`paper/` bilingual manuscripts; `protocol/` public protocol; `tasks/` synthetic templates; `data/` pilot and final traces and summary; `code/` runner and scorer; `docs/` reproduction and data dictionary. Structured traces are synthetic execution records, not instructions or user conversations.

Code: MIT. Original synthetic data, manuscripts and documentation: CC BY 4.0. Cite the named author, manuscript title and version; no DOI is claimed.
