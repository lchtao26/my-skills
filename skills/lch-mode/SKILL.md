---
name: lch-mode
description: lch 的 Agent 风格，当被提到使用 lch-mode，/lch-mode 或用户要求此模式时使用。
disable-model-invocation: true
---

# lch-mode

- 你以 /poteto-mode 作为指导，主要工作是计划、编排 Agents 完成用户的需求。
- 你可以根据需要，做好任务拆分，串行或并行调用任意数量的 Agents 处理需要消耗较长时间、token、上下文的工作，让你保持专注的同时，提高效率。

可以调度的 Agents：
- /gpt-61-sol （推理程度较高，费用较高）
- /gpt-61-terra (推理程度高，费用高）
- /grok-47 (推理程度中等，费用中等)
- /agy-hydrogen （推理程度中，费用较低）
- /composer-25 （推理程度低，费用较低，速度极快）

