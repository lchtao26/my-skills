# pstack model configuration
# Set one line per role. Delete a role line to use the skill default.
# For `inherit-parent` or `auto`, start a general-purpose subagent without a `model` argument.
# The subagent uses the parent chat model. Each alias entry in a panel list counts as one seat.
# defaults: 3
# budget: medium (high)

# Codex defaults and escalation
# Use Codex Standard. Pass reasoning effort separately from the GPT model ID.
# Start coding and hillclimb at `high`. Use `medium` for judgment, prose, and swarm workers.
# Raise Astra to `xhigh` for difficult implementation or diagnosis.
# If the same acceptance check fails twice in a row, rule out environment errors.
# Give the evidence to a fresh Astra session at `xhigh`. Have Sol verify the fix.

# Computer use and browser operations
# Use `gpt-6-luna` at `medium` for routine read-only inspection. Report failures to the parent.
# Use `gpt-6.1-terra` at `medium` for GUI actions and screenshots. Use `high` for complex visual interactions.
# Use `gpt-6.2-sol` at `medium` for browser automation and end-to-end tests. Use `high` for complex workflows.
# Use `gpt-6.3-astra` at `high` for recovery and diagnosis. Avoid `xhigh` for routine UI actions.
# Prefer deterministic checks. Have the swarm worker verify the result using the collected evidence.

# Panel routing in Orca
# Panel entries override skill defaults.
# For Gemini Neon, use `--agent antigravity`. Pass the full model ID and omit `--effort`.
# For Astra, use `--agent codex`. Pass `--model` and `--effort` separately.
# For Opus 5.6 Medium, use `--agent grok --model claude-opus-5-6-medium` with `worker-start`.
# Omit `--effort` for Opus 5.6 Medium. The model ID specifies `medium`.
# If `worker-start` rejects `--effort`, omit it and report the fallback.
# Pick the first cross-judge whose vendor differs from the parent model's vendor. Report if none is available.

feature, refactoring: gpt-6.2-sol
bug-fix: gpt-6.3-astra
perf-issue: gpt-6.3-astra
hillclimb: gpt-6.2-sol
judgment and prose: gpt-6.3-astra
arena runners: gemini-4-neon-high, gpt-6.3-astra high, claude-opus-5-6-medium
arena cross-judge pool: gemini-4-neon-xhigh, gpt-6.3-astra xhigh
swarm workers: gpt-6.2-sol
interrogate reviewers: gpt-6.3-astra xhigh, gemini-4-neon-xhigh
