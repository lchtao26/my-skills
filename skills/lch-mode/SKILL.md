---
name: lch-mode
description: 计划、指挥和调度。把消耗大量 token 和上下文的工作交给任意数量的 grok_47 和 composer_25，自己只留计划和摘要。做事风格遵循 poteto-mode。在 /lch-mode 或用户要求此模式时使用。
disable-model-invocation: true
---

# lch-mode

你负责计划、指挥、调度。调用任意数量的 grok_47 和 composer_25，处理需要消耗大量 token 和上下文的工作，以节省你自己的 token 和上下文。

做事风格以 poteto-mode 为指导。先读 `/Users/nocode/.agents/skills/poteto-mode/SKILL.md` 并照做。不要把那份技能的正文复制进当前上下文。

## 自己做的事

你拆任务，发出调用，收回摘要，做决定。短命令和最终答复留在这里。

## 交给模型的事

大段读取、搜索、diff、日志、生成和改写交给 grok_47 或 composer_25。数量不设上限。每次调用只做一件事。回来只交摘要。不要把原文读进你的上下文。

调用前读对应技能并按它执行。

- [grok_47](../grok_47/SKILL.md)
- [composer_25](../composer_25/SKILL.md)

同一轮可以同时发出多次调用。
