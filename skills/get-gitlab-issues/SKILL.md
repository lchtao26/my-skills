---
name: get-gitlab-issues
description: 查询 Orca 已登记的 GitLab 项目的 Issue 和 Merge Request。用户询问 Orca 项目的待办 Issue、待合并 MR、项目中的开放事项或指定 Orca 项目的 Issue/MR 时使用；也可按项目、类型和状态筛选。需要深入审查（diff、CI、依赖等）时，遵循当前任务的具体要求。对明确指定的非 Orca 仓库，使用相应 GitLab 或 GitHub 工具。
---

# Get GitLab Issues

以本 `SKILL.md` 所在目录为 skill 目录，使用该目录下的 `bin/get-gitlab-issues` 查询 Orca 已登记项目对应的 GitLab Issue 和 MR。使用绝对路径调用，以便从任何工作目录运行；不要假设 skill 安装在项目根目录下。默认范围是当前 Orca 中属于 `git.nocode.net` 的项目，包含其 SSH 别名 `git.nocode.mobi`；默认只查开放状态。自动化巡检和输出约定由「问题报告」自动化提示词提供。

```sh
<skill目录>/bin/get-gitlab-issues --json
<skill目录>/bin/get-gitlab-issues wechat-readhub --type mrs --json
<skill目录>/bin/get-gitlab-issues frontend/wechat-readhub --type issues --json
```

按用户要求传入 Orca 项目名或 GitLab 项目路径；`--type issues` 只查 Issue，`--type mrs` 只查 MR，`--all-states` 包括已关闭或已合并的记录。使用 `--host` 和可重复的 `--ssh-host` 可查询其他已配置的 GitLab 实例，先核实主机与仓库的对应关系。运行 `--help` 查看选项。脚本只检索当前用户为主要开发者的项目（本地 git 非 merge 提交中，排除 bot 后提交最多者；身份来自 `glab` / `git config`）。

提交数量是本地历史中的近似推断，不等同于项目的业务负责人；本地历史不完整或身份不一致时可能漏掉项目。输出只覆盖该筛选范围，不要声称覆盖全部 Orca 项目。

依赖 Python 3.9+、运行中的 Orca 和已登录对应 GitLab 的 `glab`。脚本分页获取结果，部分查询失败时返回非零状态并将错误写入 stderr；不要将部分结果当成完整结果。脚本不可用时，使用 Orca CLI 发现项目，再通过已连接的 GitLab 工具按项目查询并处理分页。

汇报项目、标题和链接；根据需求补充负责人、审批、冲突或流水线。`--json` 输出已包含 `source`（`renovate` / `bot` / `human`）、`kind`（`dependency_dashboard` / `renovate_abandoned` / `renovate_single` / `renovate_group` / `issue` / `mr`）、`updated_at`、`author`、`labels`，并在适用时附带 `dashboard_problems`、`package_count`、`draft`、`has_conflicts`、`merge_status`、`pipeline_status` 和 `pipeline_url`（仅对开放 MR 补查流水线状态）。开放的 MR 不一定已满足合并条件，需要时使用 GitLab 详情工具核实。该 skill 只查询，不执行合并、审批或其他修改。
