# Study 002 · 任务状态
**从完成判定到失效定位：状态证据如何影响长程 Agent 的恢复质量**

Kacie Wong｜独立研究者｜AI Agent Reliability Lab｜wongkacie0@gmail.com

研究计划：面向长程任务的工具型 LLM Agent 证据驱动可靠性研究。Kacie Wong 主导研究方向、提供方法指导并审查结果解释。本研究手稿未经同行评审；本次披露修订不创建软件或数据新版。[English](README.md)

在探查与修复预算相同的条件下，可核对的版本证据能否帮助定位失效状态？在 24 个留出合成模板中，两类故障条件的完整定位为 7/48 对 48/48，平均有效进度保留率为 86.05% 对 100%。192 条主轨迹和 960 条顺序敏感性轨迹复用同批模板，并非 1,152 个独立任务。结果不能证明总体工作量下降、通过 5 个百分点误报护栏，或可泛化至真实部署。

[中文稿](paper/paper.zh.md) · [英文稿](paper/paper.en.md) · [历史资产发布](https://github.com/kkkkkkacie/stage2-agent-reliability/releases/tag/v1.0.0) · [固定提交中的协议、数据、代码和复算说明](https://github.com/kkkkkkacie/stage2-agent-reliability/tree/5167e91d64418dc6169d85c71325977df4bb33ef)。请引用既有发布版本，不将本草案引用为新 Release。原始文稿和数据按 LICENSE-DATA 中的 CC BY 4.0 范围使用，软件为 MIT；不声明 DOI。
