# Development

## Project conventions

- Manage dependencies and commands with Poetry. The package supports Python
  3.10 and newer.
- Keep runtime dependencies to the Python standard library unless a feature
  clearly requires more.
- Keep command-line argument handling in `mdbyyear/cli.py` and file-selection
  and move logic in `mdbyyear/core.py`.
- Use `pathlib.Path` for filesystem paths and preserve the CLI's explicit
  error reporting.

## Development commands

Use the Makefile targets to install dependencies and run the tests:

```sh
make install
make build
make test
```

To install the command globally from the local checkout, install
[pipx](https://pipx.pypa.io/) and run:

```sh
make install-g
```

## Validation

- Add focused pytest coverage for behavior changes, using temporary directories
  for filesystem operations.
- Pass a fixed `current_year` to `organize_files` in tests that exercise year
  filtering.
- Run the project tests with `poetry run pytest` from this directory.

## Behavior

### Files and folders

- One or more data folders can be passed as targets. Each is processed
  independently. Only **direct** files in each folder are checked; nested
  folders are not searched.

### Matching and organization

- Only files with a `.md` extension are considered. The extension check is
  case-insensitive, and other file types are left untouched.
- A filename must start with a four-digit year followed by a hyphen or a
  space, or have `.md` immediately after the year (for example,
  `2025-01-02 note.md`, `2025 note.md`, or `2025.md`). The year determines
  the destination subfolder, and the original filename is preserved.
- Year subfolders are created only when a file is moved into them.

### Edge cases

- Markdown files **without** a matching year prefix are left untouched.
- Files with a prefix from the **current year** are **skipped** unless
  `--include-current-year` is passed.
- A destination file is never overwritten. If it **already exists**, the
  conflict is reported and the source remains in place.

### Errors

- The target must be an existing directory. If it is not, or a filesystem
  operation fails, the command reports the error and exits with a nonzero
  status.
