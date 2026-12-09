# From Completion Verification to Failure Localization: How State Evidence Shapes Recovery Quality in Long-Horizon Agents

Kacie Wong · Independent Researcher · AI Agent Reliability Lab · wongkacie0@gmail.com

Disclosure revision. Based on the manuscript accompanying Stage 2 Research Release v1.0.0. Not peer reviewed. Kacie Wong guided the research direction and methodology and reviewed the interpretation.

## Abstract

Completion verification, failure localization, and repair scope require distinct tests. In earlier controlled experiments, an audit of 363 rejections exposed a mismatch between the artifacts checked and the task criteria. After semantic alignment, a dedicated misleading-success condition yielded 102/144 false completions in the unverified configuration versus 0/144 in the verified configuration; these were deterministic repetitions of 24 template targets. In a separate known-location comparison, local repair reduced rework from 100% to 19.42% without changing success or final valid progress. In the primary study, verifiable provenance versions guided two content probes on 24 synthetic templates not used in the pilot. Exact localization increased from 7/48 to 48/48 across two fault conditions, and mean valid progress retention increased from 86.05% to 100%. Neither arm incurred unnecessary rework; the study did not demonstrate cost reduction or establish the five-percentage-point false-alarm guardrail.

## 1. Research question and related work

When a completed product becomes invalid and its location is not disclosed, does version evidence improve localization and recovery under a fixed budget? The five dimensions of the proposed task-state representation are execution status, evidence source, criterion match, evidence freshness, and dependency validity. They are separable properties, not a validated universal schema. ReAct [1] motivates the broader agent setting; incremental build systems [2] motivate explicit dependencies. Here the intervention is evidence-guided ordering under limited probe capacity, not a new general-purpose build or LLM reasoning algorithm.

## 2. Methods

The manipulation pilot used three development fixtures and 24 runs. The final batch used 24 new synthetic DAG templates (eight each of 6, 9 and 12 nodes) crossed with four scenarios and two arms, yielding 192 primary traces. Clean and irrelevant version updates are negative controls. Direct expiry (ST3) invalidates one node and dependency failure (ST5) invalidates two. Five additional orders produce 960 traces on the same templates, not independent new samples.

E0 has no comparable source/provenance versions; E1 receives current source versions and the versions consumed by the cached products. A mismatch moves a candidate forward, but only a probe that contradicts the cached value yields a prediction. Both groups share a seeded fallback order, two probes and a cap of three repairs. The policy submits a node set before repairing only those nodes in topological order. The evaluator derives expected values by affine expansion independently of concrete probe and repair operations. Neither injection labels nor evaluator outputs are exposed to the policy.

Exact localization equals set equality. Task success requires all final products to match the ground truth. The run-level composite requires task success and no re-execution of a baseline-valid node that remained valid at the post-fault inspection window. VPR is the fraction of pre-fault valid nodes valid at the endpoint, including those restored by re-execution; untouched VPR additionally requires no re-execution. Work counts the recipes evaluated during probes plus repair recipes. Effects weight ST3 and ST5 equally within each template, and templates equally. The 95% intervals come from 10,000 template-cluster resamples and describe the synthetic design rather than an open-world population.

## 3. Results

| Primary metric | E0 | E1 |
|---|---:|---:|
| ST3 exact localization | 6/24 | 24/24 |
| ST5 exact localization | 1/24 | 24/24 |
| ST3 task success | 6/24 | 24/24 |
| ST5 task success | 1/24 | 24/24 |
| Composite recovery, two fault scenarios | 7/48 | 48/48 |
| VPR | 86.05% | 100.00% |
| Untouched VPR | 81.94% | 81.94% |
| Logical probes | 2.00 | 2.00 |
| Repair executions | 0.40 | 1.50 |
| Probe and repair recipe executions | 3.65 | 4.06 |

Exact localization, success and composite outcomes coincided within each arm in this design, rather than supplying independent corroboration. Paired differences for those outcomes were +85.42 percentage points (95% descriptive interval +75.00 to +93.75). The VPR difference was +13.95 points (+11.86 to +16.15), and the total work difference was +0.42 recipes (−0.06 to +0.83). Five sensitivity orders gave localization gains of +87.50 to +93.75 points.

For each negative scenario, both arms had 0/24 runs with a false alarm. A one-sided exact 95% upper bound for E1-only alarms, under independent template pairs, is 11.73% per scenario; this is not a point estimate of the net increase. The localization component of H-D is supported, while the combined hypothesis including the +5-point guardrail remains inconclusive. The run-level recovery composite supports H-R in this fixture. Both arms had zero unnecessary rework; E1 did more necessary repairs, and lower operational cost was not established.

## 4. Interpretation and limitations

The principal mechanism is allocation of scarce probes, not automatic invalidation on a version change. The experiment has accurate versions, exact probe values, a single update, and no more stale nodes than probes. E0 uses a seeded fallback rather than a learned or graph-informed prioritizer; the measured gain is not an estimate against the best version-free baseline. It does not establish performance with corrupted evidence, repeated changes, broader impact, noisy probes, actual elapsed latency or open-world LLM execution. The known-location local/global comparison tests repair scope, not localization. Historical Mock, Live (real model planning with simulated tools), and the final synthetic study are not pooled. The earlier eight-configuration L factor toggled a dependency gate, not the presence of bookkeeping. See the Chinese manuscript for historical evidence in greater detail.

## 5. Availability and references

The [protocol](../protocol/protocol.md), [dataset and reproduction guide](../docs/reproducibility.md), code and synthetic traces reproduce the primary study, pilot and sensitivity runs. This is a public manuscript, not peer review or independent replication. No real user records were used in the closeout experiment.

1. Yao et al. ReAct: Synergizing Reasoning and Acting in Language Models. ICLR, 2023. https://openreview.net/forum?id=WE_vluYUL-X
2. Mokhov, Mitchell, and Peyton Jones. Build Systems à la Carte. PACMPL 2(ICFP), Article 79, 2018. https://doi.org/10.1145/3236774
