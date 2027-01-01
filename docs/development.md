# Development guide

## Set up

You need [uv](https://docs.astral.sh/uv/). It installs Python for you.

```sh
uv sync
```

## Checks

| Command | What it does |
| --- | --- |
| `uv run pytest` | Tests |
| `uv run ruff format` | Format |
| `uv run ruff check --fix` | Lint |
| `uv run mypy` | Types |

Before opening a pull request, run them all:

```sh
uv run ruff format --check && uv run ruff check && uv run mypy && uv run pytest
```

## Layout

| Path | What it is |
| --- | --- |
| `src/my_project/__init__.py` | The public API, listed in `__all__` |
| `tests/` | Tests |

## Releases

Maintainers do not edit versions by hand. After each merge, [Release Please](https://github.com/googleapis/release-please) updates a release pull request with the next version and the [changelog](../CHANGELOG.md), from the titles of the merged pull requests. Merging that pull request creates the tag and the GitHub release.

GitHub does not start CI by itself on a pull request opened by a workflow. When the release pull request asks for it, review the changes and choose **Approve workflows to run**.

The release goes to PyPI through [trusted publishing](https://docs.pypi.org/trusted-publishers/), without a token. Before the first version:

1. On PyPI, add a pending publisher with this repository and `release.yml`.
2. Create the repository variable `PUBLISH` with the value `true`.
