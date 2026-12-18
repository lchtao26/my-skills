# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit the subagent `model` and spawn a general-purpose subagent). Alias entries in a panel list still count toward its fan-out.
# defaults: 3
# budget: large (xhigh)
# After two consecutive failed verification attempts on the same task, escalate from gpt-6.2-sol to gpt-6.3-astra at xhigh.
# Use Gemini via Orca Antigravity: orca agent launch --agent antigravity --model gemini-4-neon-xhigh --prompt "<task>".
# Use GPT-6 Luna via Orca for routine read-only tasks: orca agent launch --agent codex --model gpt-6-luna --effort medium --prompt "<task>". Escalate failures to the parent agent.
# Use GPT-6.1 Terra via Orca for end-to-end tests: orca agent launch --agent codex --model gpt-6.1-terra --effort high --prompt "<task>".
# Use Grok 4.7 via Orca for Arena entries: orca agent launch --agent grok --model grok-4.7 --effort xhigh --prompt "<task>".
feature, refactoring: gpt-6.2-sol
bug-fix: gpt-6.3-astra
perf-issue: gpt-6.3-astra
hillclimb: gpt-6.2-sol
judgment and prose: gpt-6.3-astra
arena runners: gpt-6.3-astra, grok-4.7, gemini-4-neon-xhigh
arena cross-judge pool: gemini-4-neon-xhigh, grok-4.7
swarm workers: gpt-6.1-terra
interrogate reviewers: gpt-6.3-astra, gpt-6.2-sol, gemini-4-neon-xhigh
