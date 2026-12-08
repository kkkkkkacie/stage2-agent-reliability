# Reproduction and data dictionary / 复现与数据字典

Use CPython 3.13; only the standard library is required. No network, credentials or external model are needed. 在仓库根目录运行（输出目录必须已存在且为空）：

```sh
mkdir replay
python3 code/run_stage2_version_final.py replay
diff data/stage2-version-final-summary.json replay/stage2-version-final-summary.json
diff data/runs-stage2-version-final-1152.jsonl replay/runs-stage2-version-final-1152.jsonl
```

Pilot / 预实验：`python3 code/run_stage2_version_pilot.py replay/pilot.jsonl`.

| Trace field | Meaning / 含义 |
|---|---|
| `template`, `scenario`, `arm`, `seed` | Unique key / 唯一复合键。6021 = 主分析；6022–6026 = 敏感性 |
| `observed` | Policy inputs, cached values, versions and budgets / 策略观测与预算 |
| `source_initial`, `source_now`, `event_target` | Evaluation-only environment log / 仅用于评估的事件记录 |
| `truth_before`, `truth_now`, `final` | Initial expected, updated expected, actual final products / 初始期望、更新后期望、最终实际产物 |
| `order`, `trace` | Common fallback order and probe → submit → repair actions / 备用顺序及探查、提交、补执行轨迹 |
| `outcome` | Exact localization, task success, composite, VPR, untouched fraction, rework, alarms and workload / 定位、成功、复合指标、进度、返工、误报与操作量 |

`tasks/templates.json` lists the generated DAGs, offsets, initial source values, event targets and expected invalid sets. These are synthetic fixtures, not realistic user tasks. The summary records script SHA-256 hashes, cell means and paired bootstrap intervals. The pilot has its own development-fixture schema and is not pooled. Historical claims are not replayed by these scripts.
