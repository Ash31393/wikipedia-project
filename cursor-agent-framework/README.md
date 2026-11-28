# Cursor Agent Framework — Learning First

A reusable, **learning-first** Cursor template. The main agent supplies manageable code snippets and brief explanations; you copy, run and verify. Specialist agents review tests and write deeper learning materials after meaningful checkpoints.

## Quick start
1. Open this repository in Cursor. `AGENTS.md` provides the main workflow instructions.
2. Review `agent-workflow/WORKFLOW_SETTINGS.yaml` and switch options or languages on/off.
3. Give Cursor a concrete project task. Say **"run a learning checkpoint"** when you want reports now.
4. For an existing project, copy `AGENTS.md`, `.cursor/`, and `agent-workflow/` into it. Merge with existing handoff files rather than overwriting.
5. Do **not** copy example documentation as proof that work was completed; these files start as templates.

Before moving to the next section, the main agent explains what the current section does, shows what was verified, and connects a remaining limitation to the next step. This chat update happens even when a specialist review is not due.

## Agents
- `technical-writer`: exhaustive line-by-line explanations, syntax and concepts.
- `analogy-writer`: short-to-medium plain-English analogies with limitations.
- `multi-language-educator`: cross-language syntax, semantics, and tradeoffs (based on YAML toggles).
- `test-analyst`: test planning, approved testing and explanation; no silent fixes.
- `handoff-writer`: factual progress, decisions, evidence, and next steps.

## Critical behavior
- **All settings are declarative.** YAML does not execute jobs or automatically run agents.
- `on_file_save`, `on_git_push`, and `on_meaningful_change` are *requested trigger policies*. Automatic save/push detection requires future hooks, scripts, or CI integration; these are intentionally NOT bundled.
- In particular, there is no standard local Git `post-push` hook. GitHub Actions, a wrapper, or an external orchestrator can initiate an agent run; a CI event alone does not magically run a local Cursor subagent.
- Specialist agents have separate contexts but not automatic access to the entire prior chat. Main agent must provide changed file paths, Git base, and requirements.
- Multiple agents should not edit the same file simultaneously. For safety, specialists return drafts/findings and the main agent applies approved changes.
- A YAML boolean is **not a permission boundary**. Keep real credentials away from agents; inspect commands and diffs.

## Repository layout
- `.cursor/agents/`: five reusable Cursor subagents
- `.cursor/rules/`: Git and professional practice rules
- `agent-workflow/`: configuration, handoff and educational documents

## Useful requests
- "Help me implement this feature in small pasteable steps."
- "Perform a meaningful-change checkpoint relative to dev, but don't commit."
- "Explain the new Python function in Rust and Go using enabled language settings."
- "Review tests without changing application code."

## Project-specific tooling
This repo defines **policies**, not a Python project. Add `pyproject.toml`, `uv.lock`, `.venv`, npm/Cargo/Go modules, etc. only in a real project that uses those tools. Do not commit `.venv`, `.env`, tokens, or credentials. For Python applications generally commit `uv.lock`.

See [Cursor subagent docs](https://cursor.com/docs/subagents) and [Cursor rules docs](https://cursor.com/docs/rules).
