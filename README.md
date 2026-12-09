# Study 002 · Task State
**From Completion Verification to Failure Localization: How State Evidence Shapes Recovery Quality in Long-Horizon Agents**

Kacie Wong · Independent Researcher · AI Agent Reliability Lab · wongkacie0@gmail.com

Programme: Evidence-Grounded Reliability of Long-Horizon Tool-Using LLM Agents. Kacie Wong guided the research direction and methodology and reviewed the interpretation. Public research manuscript, not peer reviewed. This disclosure update does not create a new software or dataset release. [中文](README.zh-CN.md).

Under a fixed probe and repair budget, does versioned evidence help locate invalidated state? On 24 held-out synthetic templates, the study reports complete localization of 7/48 versus 48/48 in two fault scenarios, and mean valid progress retention of 86.05% versus 100%. The 192 primary traces and 960 order-sensitivity traces reuse the same templates. They are not 1,152 independent tasks. These findings do not establish lower total work, passage of the five-point false-alarm guardrail, or reliability on deployed agents.

[English manuscript](paper/paper.en.md) · [Chinese manuscript](paper/paper.zh.md) · [Historical artifact release](https://github.com/kkkkkkacie/stage2-agent-reliability/releases/tag/v1.0.0) · [Protocol, data, code and reproduction instructions at the fixed commit](https://github.com/kkkkkkacie/stage2-agent-reliability/tree/5167e91d64418dc6169d85c71325977df4bb33ef). Cite the versioned study, not this draft as a new release. Original documents and data: CC BY 4.0 within LICENSE-DATA scope; software: MIT. No DOI claimed.