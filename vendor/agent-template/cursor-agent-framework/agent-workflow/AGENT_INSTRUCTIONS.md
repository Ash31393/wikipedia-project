# Agent Workflow Instructions

## Purpose
Maintain a learning-first collaboration: main agent gives small pieces of working code, explains briefly, user copies/pastes and executes; read-only specialists develop deep notes and independent test interpretation.

## Session start
1. Read `AGENTS.md` and `WORKFLOW_SETTINGS.yaml`.
2. Determine current task, branch and repo; inspect current code and handoff.
3. Identify existing formatter, environment manager, lockfiles, test runner and CI before suggesting changes.
4. Confirm code destination and provide limited code blocks for the user to apply.

## Checkpoints
Use the section checkpoint in `../AGENTS.md` after each usable outcome, including exercises and uncommitted work. The main agent owns that update and the basic verification. A specialist review is a deeper checkpoint and can happen as soon as the relevant code or test evidence is available during a section.


A meaningful Git change is a substantial behavior, algorithm, API, dependency/tooling, or learning milestone change. Compare with a known baseline; include uncommitted and staged changes if requested. Do not assume `git push` triggers anything automatically.

At a checkpoint, if enabled: request a Technical Writer draft (deep), Analogy Writer draft (short/medium), Multi-Language comparison draft (relevant enabled languages), Test Analyst findings (authorized tests only), Handoff Writer summary. The main agent presents only a brief result in chat and coordinates approved updates to docs.

## No duplicate lessons
Before adding a lesson, review existing documentation. If unchanged, leave it. If behavior changes, update affected explanation and record which revision is covered. Preserve a short history of valuable learning from bugs but remove stale claims about current code.

## Honesty and safety
Distinguish PROPOSED, APPLIED, TESTED, COMMITTED, PUSHED. Never fabricate results. Never expose .env values, credentials, patient info, keys, or private database contents. No automatic commit, push, merge, dependency install, destructive command, or production deployment. Avoid concurrent edits to the same path. Ask before affecting real services or stateful test data.
