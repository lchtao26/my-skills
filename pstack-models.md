# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit the subagent `model` and spawn a general-purpose subagent). Alias entries in a panel list still count toward its fan-out.
# defaults: 3
# budget: medium (high)

# Use Codex Standard. Pass reasoning effort separately from the GPT model ID.
# Start coding and hillclimb at high. Use medium for judgment, prose and swarm workers.
# Raise Astra to xhigh for difficult implementation or diagnosis.
# After two consecutive failures of the same acceptance check, rule out environment
# errors and hand the evidence to a fresh Astra xhigh session. Sol verifies the fix.

# Computer use and browser operations
# Use gpt-6-luna medium for routine read-only inspection. Return failures to the parent.
# Use gpt-6.1-terra medium for GUI actions and screenshots, high for complex visual interactions.
# Use gpt-6.2-sol medium for browser automation and E2E tests, high for complex workflows.
# Use gpt-6.3-astra high for recovery and diagnosis. Avoid xhigh for routine UI actions.
# Prefer deterministic checks. The swarm worker makes the final verification using the collected evidence.

# Panel entries override skill defaults. For Gemini, pass the full model ID to Orca without a separate effort; for Codex, pass effort separately.
# Use --agent antigravity for Gemini Neon and --agent codex for Astra.
# If worker-start rejects the effort, omit it and report the fallback.
# Pick the first cross-judge from a different vendor than the parent. Report if none is available.

feature, refactoring: gpt-6.3-astra
bug-fix: gpt-6.3-astra
perf-issue: gpt-6.3-astra
hillclimb: gpt-6.2-sol
judgment and prose: gpt-6.3-astra
arena runners: gemini-4-neon-high, gpt-6.3-astra high
arena cross-judge pool: gemini-4-neon-xhigh, gpt-6.3-astra xhigh
swarm workers: gpt-6.2-sol
interrogate reviewers: gpt-6.3-astra xhigh, gemini-4-neon-xhigh
