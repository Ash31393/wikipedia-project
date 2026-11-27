# Legacy Setup Archive (`archive/legacy-setup/`)

This directory preserves superseded setup and project workflow files from before the repository was migrated to the `Agent-template` workflow (`vendor/agent-template`) and `uv` + `pyproject.toml` packaging.

## Archived files

| Archived Path | Original Relative Path | Superseded By | Reason |
|---|---|---|---|
| `archive/legacy-setup/backend/requirements.txt` | `backend/requirements.txt` | `pyproject.toml`, `uv.lock` | Replaced pinned `pip` requirements file with `pyproject.toml` dependency declarations and `uv.lock` lockfile. |
| `archive/legacy-setup/intro.txt` | `intro.txt` | `README.md`, `WIKIPEDIA_API_PROJECT_BRIEF.md`, `AGENTS.md`, `agent-workflow/` | Replaced initial project notes (which referenced `requirements.txt` and manual `backend` virtualenv setup) with `uv` workflow docs and Milestone 1 CLI guide. |

## Exclusion notes
- Virtual environments (`.venv/`), bytecode caches (`__pycache__/`), local SQLite databases (`*.db`), and credentials are intentionally excluded from this archive and ignored via `.gitignore`.
- Active Cursor rules and agent instructions live in `AGENTS.md`, `.cursor/`, and `agent-workflow/` at the repository root.
