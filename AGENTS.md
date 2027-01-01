# Project Instructions

## Project conventions

- Manage dependencies and commands with Poetry. The package supports Python 3.10 and newer.
- Keep runtime dependencies to the Python standard library unless a feature clearly requires more.
- Keep command-line argument handling in `mdbyyear/cli.py` and file-selection/move logic in `mdbyyear/core.py`.
- Use `pathlib.Path` for filesystem paths and preserve the CLI's explicit error reporting.

## Behavior to preserve

- See the README's Sample section for command examples and before/after behavior, including conflicts.
- Only direct files in the selected data folder are considered; do not recurse.
- A file must have a `.md` extension and start with a four-digit year followed by a hyphen or space, or have `.md` immediately after the year.
- Accept one or more explicit data-folder targets and process each independently.
- Skip files from the current year unless `--include-current-year` is passed.
- Create year directories only as needed. Never overwrite an existing destination; report the conflict and leave the source untouched.
- Leave nonmatching Markdown files and other file types untouched.

## Validation

- Add focused pytest coverage for behavior changes, using temporary directories for filesystem operations.
- Pass a fixed `current_year` to `organize_files` in tests that exercise year filtering.
- Run the project tests with `poetry run pytest` from this directory.
