---
name: get-sentry-issues
description: 查询 Orca 登记项目在 Sentry 中最近 24 小时活跃的 Issue，按项目展示等级、状态和标题。用户调用 /get-sentry-issues 或要求查看 Orca 项目的 Sentry Issue 时使用。
---

# 查询 Sentry Issue

以本 `SKILL.md` 所在目录为 skill 目录，运行该目录下的 `bin/get-sentry-issues` 获取 Issue 详情。使用绝对路径调用，以便从任何工作目录运行；不要假设 skill 安装在项目根目录下。

默认查询过去 24 小时，显示 Issue 数量至少为 2 的匹配项目，包含所有等级和状态。`--min 0` 包含数量为 0 或 1 的项目，`--org <slug>` 指定 Sentry 组织，`--mapping <路径>` 指定映射文件。默认映射文件为 skill 目录中的 `sentry-projects.json`，格式为 Git 远程 canonicalKey 到 Sentry 项目 slug 数组的 JSON 对象。未配置映射时，同名匹配仅为候选；未匹配的项目不能视为没有 Issue。

需要 Python 3、运行中的 Orca 和已登录的 Sentry CLI。查询或分页失败时报告错误，不要将部分结果当作完整结果。按项目展示输出中的 ID、等级、状态和标题；单个 Issue 可用 `sentry issue view <组织>/<Issue短ID>` 查询。
