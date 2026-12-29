# Contributing to Tabularium Orbis

Start with the README in the repository you want to change. If it has its own contribution guide, follow that guide.

## Report a problem

Open an issue in the affected repository. Include the library version, a small example, the result you got, and what you expected. For a data correction, link to the source and identify the release or effective date. A difference between two editions of a standard can explain a surprising result.

## Propose a change

- For a new dataset or a change to a public API, open an issue first so maintainers can discuss scope and compatibility.
- Keep each pull request focused. Add a regression test for changed behavior and update examples when callers need to do something differently.
- For generated data, update the inputs or generator and regenerate the tables. Record the source version, license, and checksums where the project tracks them.
- Describe what changed, why, and which checks you ran. Flag any checks you could not run.

For [Choros for Rust](https://github.com/tabularium-orbis/choros-rs), run the following from the repository root.

```sh
cargo run -p choros-gen -- --check
cargo fmt --all --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
```

For [Choros for Python](https://github.com/tabularium-orbis/choros-py), run the following from the repository root, with [Ruff](https://docs.astral.sh/ruff/) installed.

```sh
python3 generate.py --check
ruff format --check .
ruff check .
PYTHONPATH=src python3 -m unittest discover -s tests
```

Use [Conventional Commits](https://www.conventionalcommits.org/) for commit subjects, for example `fix(data): preserve leading zeros in numeric codes`.
