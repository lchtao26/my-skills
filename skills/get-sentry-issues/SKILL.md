---
name: get-sentry-issues
description: 查询 Orca 项目的 Sentry Issue。用户调用 /get-sentry-issues 或要求查看 Orca 项目的 Sentry Issue 时使用。
---

# 查询 Sentry Issue

运行本 skill 目录下的 `bin/get-sentry-issues`，按用户要求传入参数；需要时运行 `--help`。使用绝对路径，报告查询结果和错误。同名匹配只是候选关联，未匹配仓库不代表没有 issue。事件数来自 Sentry 返回的时间桶，桶边界可能与精确查询窗口不完全一致；缺失指标是未知，不能视为零。首次和最近出现时间不一定限于查询窗口。用户数和 release 需要另行查询验证，不能用历史累计值代替窗口值。不要仅凭标题判断事件是否为噪声。
