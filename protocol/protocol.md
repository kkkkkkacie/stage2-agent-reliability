# 公开协议与批次登记 / Public protocol and experiment register

本文件整理项目内运行前冻结的结题口径，不是外部预注册证明。This is a public transcription of the internally frozen design, not a claim of external preregistration.

## 研究模型 / Research model

状态表示区分执行状态、证据来源、判据匹配、新鲜度与依赖有效性；最后一轮仅操纵可核对版本字段，不声称单独验证全部维度。The five dimensions are execution status, evidence source, criterion match, freshness and dependency validity. The final contrast changes access to provenance versions, not each dimension separately.

## 批次与故障 / Batches and faults

| Batch | Scope and boundary |
|---|---|
| v2 / v3 / v4 | 分别为判据缺陷历史批次、语义修复批次和伪成功拒绝实验；不合并。 / Historical criteria defect, semantic repair, and misleading-success challenge respectively; not pooled. |
| L×V×R | 144 pilot and 1,008 holdout runs. L only toggled the dependency gate, V verification, R replanning. All cells retained internal records. |
| ST3 scope comparison | 24 matched templates; known expiry location, local versus global reset of started nodes. |
| Alternate source and Live | 96 Mock runs with/without fallback source plus switch policy; 32 separate Live runs used real model planning with simulated tools. Histories are summarized, not rerun by this package. |
| Version pilot | 3 fixtures × 4 scenarios × 2 arms = 24 runs; manipulation check only. |
| Final version evidence | 24 new synthetic templates × 4 scenarios × 2 arms = 192 primary records; five extra orders on the same templates = 960 sensitivity records. |

故障分类 / Fault taxonomy: ST1 状态遗漏 / state omission; ST2 虚报 / false completion claim; ST3 直接过期 / direct expiry; ST4 来源冲突 / source conflict; ST5 依赖失效 / dependency invalidation; ST6 修复污染 / recovery contamination. ST6 requires a repair opportunity and was not included in the balanced historical factorial grid. The final version study includes ST3, ST5, clean and irrelevant version update.

## 结题冻结口径 / Frozen closeout settings

- Templates: 0–23, 6/9/12 nodes with eight templates per size, alternating chain and fork patterns; fixture seed 271901. One source update per fault, with 0/0/1/2 invalid nodes for clean, irrelevant, ST3 and ST5. Both arms share cached outputs and scenario events.
- E0: versions unavailable. E1: current source versions and consumed versions visible. Only prioritization changes; mismatch is not itself an invalidity verdict. Both arms use the same fallback ordering, two content probes and at most three repairs. Primary order seed 6021, sensitivity 6022–6026. Repair is limited to the submitted set, in DAG order. The scorer uses an independent affine calculation and does not expose truth to the policy.
- H-D: target +10 percentage points in exact localization and at most +5 points of added false alarms. H-R: a positive lower bound for the paired difference in the run-level composite (task success and no unnecessary rework). Weight ST3 and ST5 equally within template, then weight 24 templates equally. Descriptive 95% percentile intervals use 10,000 template-cluster resamples, seed 20614. The one-sided zero-count bound for E1-only alarms is per negative scenario, conditional on independent pairs.
- No post-result sample extension. No external generalization or low false-alarm guarantee. 主实验与敏感性复跑分报，不把重复当独立样本；保留负面结果和不确定性。Detailed next-project plans and private execution logs are excluded.
