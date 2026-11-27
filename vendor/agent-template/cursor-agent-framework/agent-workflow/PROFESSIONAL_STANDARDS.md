# Professional Practices — Learning Reference

**Not an audit of any existing repository.** Main agent should introduce these tools when appropriate and explain exact commands and tradeoffs.

## Python
- `uv` handles project/dependency workflow; `uv init`, `uv add --dev ruff pytest pyright`, `uv sync`, `uv run pytest` (subject to actual project).
- `pyproject.toml` centralizes package/tool configuration; `uv.lock` records resolved deps; `.venv/` is disposable local environment and should be ignored by Git.
- Ruff for linting/formatting; Pyright for typing; pytest for automated tests. Avoid competing formatters.
- Prefer project-selected interpreter to assuming the global `C:\Python314\python.exe` applies to every project.

## JS / TypeScript / React / Expo
- Respect existing npm/pnpm/yarn lockfile, use ESLint + Prettier, test with Vitest/Jest/framework tools and Playwright for UI integration when appropriate.
- Explain TypeScript types, React state/effects, component boundaries and API contracts.

## Systems / compiled languages
- Rust: Cargo, `cargo fmt --check`, `cargo clippy`, `cargo test`.
- C/C++: appropriate compiler flags, clang-format, debugger, CMake when projects grow; discuss undefined behavior and memory.
- Go: gofmt, go vet, go test; modules.
- Java: Gradle/Maven, formatting, JUnit; C#: dotnet, EditorConfig, format, tests.

## PHP / SQL / Docker
- PHP: Composer, consistent style and static analysis.
- SQL: parameterized queries, migrations, transactions, indexes, test database.
- Docker: compose config validation, volumes/networks, least privilege, health checks and secrets. Treat production and personal NAS workloads as sensitive.

## Git / CI
- Work on feature branch, inspect changes and test before PR, use CI checks and informative commits. No silent pushes/merges.

## How to teach
1. Inspect project before suggesting change.
2. Explain why a tool improves quality.
3. Provide one small setup step, state whether it changes files.
4. Let user execute and report results.
5. Verify configurations and document changes without claiming unobserved successes.
