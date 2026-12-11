# Contributing

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pre-commit install             # enables the commit message check
pytest
```

## Commit messages

Commits follow [Conventional Commits](https://www.conventionalcommits.org/), with titles in English:

```
<type>(<optional scope>): <description>

<optional body explaining what changed and why>
```

| Type | Use it for |
|---|---|
| `feat` | a new feature |
| `fix` | a bug fix |
| `test` | adding or changing tests |
| `docs` | documentation only |
| `refactor` | code changes that neither fix a bug nor add a feature |
| `perf` | performance improvements |
| `style` | formatting, no code change |
| `build` | dependencies and packaging |
| `ci` | GitHub Actions workflows |
| `chore` | other maintenance (scripts, generated results) |
| `revert` | reverting a previous commit |

Rules checked automatically by `scripts/commit_msg_lint.py`:

- the header has at most 72 characters;
- the description starts with a lowercase letter and has no final period;
- the header uses only ASCII characters;
- a blank line separates the header from the body;
- body lines have at most 100 characters.

Write the description in the imperative mood ("add", "fix", not "added", "fixes").
The linter cannot check this, nor whether the text is really in English.

Examples:

```
fix: let fire reach the grid border
test(model): cover state transitions
docs: add tests section to the README
```

The check runs locally through the `commit-msg` hook and again on every pull request.
