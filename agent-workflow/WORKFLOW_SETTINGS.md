# Workflow Settings Reference

Edit booleans in `WORKFLOW_SETTINGS.yaml`; do not toggle fields here. The YAML is **read as policy by the main Cursor agent**, not parsed automatically by Cursor as a native settings file. Agent obedience is not a security guarantee.

## Trigger choices
- `triggers.on_file_save`: request a learning checkpoint after saves. **Not operational until a supported file watcher/hook is built.** Frequent updates can be costly.
- `triggers.on_git_push`: request a checkpoint after successful pushes. **Not operational until CI, a wrapper, or an external integration invokes an agent**; Git has no standard local `post-push` hook.
- `triggers.on_meaningful_change`: ask main agent to review substantial Git diffs during conversation, with or without a commit.
- `triggers.on_git_commit`: optional future checkpoint after commit; could use Git hooks if implemented.
- `triggers.deduplicate_same_revision`: skip repeating explanations when both triggers refer to same change. Include working-tree identity when uncommitted.

**Current v1 implementation:** manual or main-agent-initiated meaningful-change checkpoints only. Save and push toggles are planned preferences.

## Agent toggles
Set `agents.NAME.enabled: false` to skip the specialist. Read-only investigators may run in parallel, but don't concurrently change docs. Main agent owns final integration of draft materials. Specialist authors are read-only by default.

## Multi-language toggles
Enabled `multi_language.languages` are eligible teaching targets. `compare_relevant_languages_only: true` means pick useful comparisons for this concept, not every language each time. React is a library/framework ecosystem; SQL is a query language; HTML/CSS are markup/style formats.

## Professional practices
Enabled tooling flags request recommendations and instruction **when relevant to a project's stack**. They never silently install dependencies, rewrite configuration, or grant permission. Tool choices should respect existing repo conventions.

## Lessons and documentation
Update only affected sections after verified changes. Technical writer: exhaustive line-by-line reasoning and syntax without arbitrary length cap. Analogy writer: short/medium and intuitive. Track evidence, concepts practiced versus explained, and which Git revision each lesson reflects. `max_comparison_languages` applies only when its limit flag is true.

## Future automation
When ready, add tested scripts/hooks and a clear human approval policy. A GitHub Actions push job can compute a diff/report but will not natively trigger a locally running Cursor subagent. Do not deploy automation that commits generated docs back to the same branch without loop prevention.
