# pstack model configuration
# Set one line per role. Delete a role line to use the skill default.
# For `inherit-parent` or `auto`, start a general-purpose subagent without a `model` argument.
# The subagent uses the parent chat model. Each alias entry in a panel list counts as one seat.
# defaults: 3
# budget: medium (high)

# Computer use and browser operations
# Use `gpt-6-luna` at `medium` for routine read-only inspection. Report failures to the parent.
# Use `gpt-6.1-terra` at `medium` for GUI actions and screenshots. Use `high` for complex visual interactions.
# Use `gpt-6.2-sol` at `medium` for browser automation and end-to-end tests. Use `high` for complex workflows.
# Use `gpt-6.3-astra` at `high` for recovery and diagnosis. Avoid `xhigh` for routine UI actions.
# Prefer deterministic checks. Have the swarm worker verify the result using the collected evidence.

# Run models with Orca
# Choose the agent by model ID prefix. Run the example from the coordinating Orca workspace.
# Replace 'Task brief' with the worker's instructions.
#
# `gemini-*` via Antigravity
# orca orchestration worker-start --environment local --worktree current --spec 'Task brief' \
#   --agent antigravity --model gemini-4-neon-high
# For Gemini Neon at `xhigh`, use `--model gemini-4-neon-xhigh`.
#
# `gpt-*` via Codex
# Use Codex Standard.
# orca orchestration worker-start --environment local --worktree current --spec 'Task brief' \
#   --agent codex --model gpt-6.3-astra --effort high
# For Astra at `xhigh`, change only `--effort` to `xhigh`.
#
# `claude-*` and `grok-*` via Grok
# orca orchestration worker-start --environment local --worktree current --spec 'Task brief' \
#   --agent grok --model claude-opus-5-6-medium

feature, refactoring: gpt-6.2-sol
bug-fix: gpt-6.3-astra
perf-issue: gpt-6.3-astra
hillclimb: gpt-6.2-sol
judgment and prose: gpt-6.3-astra, gemini-4-neon
arena runners: gemini-4-neon, gpt-6.3-astra, claude-opus-5-6
arena cross-judge pool: gemini-4-neon, gpt-6.3-astra
swarm workers: gpt-6.2-sol
interrogate reviewers: gpt-6.3-astra, gemini-4-neon
