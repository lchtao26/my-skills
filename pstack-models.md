# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit the subagent `model` and spawn a general-purpose subagent). Alias entries in a panel list still count toward its fan-out.
# defaults: 3
# budget: large (xhigh)
# Use only the models listed below, including for fallbacks.
# GPT effort: xhigh by default, high for panels and swarm workers.
# After two consecutive failed verification attempts on the same task, escalate from gpt-6.2-sol to gpt-6.3-astra at xhigh.
# Dispatch Gemini via Orca Antigravity. Pass the listed model ID unchanged, e.g. --model gemini-4-neon-xhigh. Do not split off --effort.
feature, refactoring: gpt-6.3-astra
bug-fix: gpt-6.3-astra
perf-issue: gpt-6.3-astra
hillclimb: gpt-6.2-sol
judgment and prose: gpt-6.3-astra
arena runners: gpt-6.3-astra, gpt-6.2-sol, gemini-4-neon-xhigh
arena cross-judge pool: gemini-4-neon-xhigh, gpt-6.2-sol
swarm workers: gpt-6.2-sol
interrogate reviewers: gpt-6.3-astra, gpt-6.2-sol, gemini-4-neon-xhigh
