# Group Markdown Files by Year
> Organize year-prefixed Markdown files into year folders.

[![Windows](https://img.shields.io/badge/Windows-supported-0078D6?logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![macOS](https://img.shields.io/badge/macOS-supported-000000?logo=apple&logoColor=white)](https://www.apple.com/macos/)
[![Linux](https://img.shields.io/badge/Linux-supported-FCC624?logo=linux&logoColor=black)](https://www.linux.org/)
[![Python version](https://img.shields.io/badge/dynamic/toml?url=https%3A%2F%2Fraw.githubusercontent.com%2FMichaelCurrin%2Fgroup-markdown-files-by-year%2Fmain%2Fpyproject.toml&query=%24.tool.poetry.dependencies.python&label=Python&logo=python&logoColor=white&color=3776AB)](https://github.com/MichaelCurrin/group-markdown-files-by-year/blob/main/pyproject.toml)
[![Poetry](https://img.shields.io/badge/Poetry-managed-60A5FA?logo=poetry&logoColor=white)](https://python-poetry.org/)

## Overview

Use `mdbyyear` to organize Markdown files in folders such as Obsidian vaults.
For each folder you pass:

1. Find year prefixes in the Markdown filenames.
1. Create a folder for each year that needs one.
1. Move each file into its matching year folder.
1. Repeat for each projet folder given.
1. Report conflicts and leave those files in place.

The CLI is written in Python and is intended to run on Windows, macOS, and
Linux. The project uses Poetry for packaging and development.

## Install

Install [pipx](https://pipx.pypa.io/) first. Choose either option below;
both install the command globally, so you can run it from any directory.

### Install from GitHub

```sh
pipx install git+https://github.com/MichaelCurrin/group-markdown-files-by-year.git
```

### Install a local clone

```sh
git clone https://github.com/MichaelCurrin/group-markdown-files-by-year.git
cd group-markdown-files-by-year
pipx install .
```

After installing, run the command from anywhere as below.

## Usage

Show command usage and available options:

```sh
mdbyyear --help
```

To organize Markdown files directly inside one data folder, pass that folder as
the target:

```sh
mdbyyear path/to/data
```

To organize multiple data folders, pass each folder as a target. Each is
processed independently:

```sh
mdbyyear path/to/project-a path/to/project-b
```

To include files from the current year, add `--include-current-year` or its
short form `-i`:

```sh
mdbyyear path/to/data -i
```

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

## Examples

The examples below show how the tool changes a collection of files.

> [!NOTE]
> For this example, the current year is `2026`, so files from `2026` are
> excluded by default.

Start with a `project/` containing these Markdown files:

```text
project/
├── 2023-11-10.md
├── 2023-12-02.md
├── 2024-06-15.md
├── 2024-09-20.md
├── 2026-01-05.md
├── 2026-04-18.md
└── notes.md
```

### Organize one project folder

Run:

```sh
mdbyyear project
```

After the default run:

```text
project/
├── 2023/
│   ├── 2023-11-10.md
│   └── 2023-12-02.md
├── 2024/
│   ├── 2024-06-15.md
│   └── 2024-09-20.md
├── 2026-01-05.md
├── 2026-04-18.md
└── notes.md
```

The year-prefixed Markdown files from 2023 and 2024 move. The 2026 files
remain in place because the current year is excluded by default, and `notes.md`
is unchanged.

### Include the current year

To include 2026 files, add `--include-current-year`:

```sh
mdbyyear project --include-current-year
```

Then `project/` will include a 2026 folder:

```text
project/
├── 2023/
│   ├── 2023-11-10.md
│   └── 2023-12-02.md
├── 2024/
│   ├── 2024-06-15.md
│   └── 2024-09-20.md
├── 2026/
│   ├── 2026-01-05.md
│   └── 2026-04-18.md
└── notes.md
```

### Organize multiple folders

Pass each folder to organize as a target:

Before:

```text
projects/
├── project-a/
│   ├── 2024-06-15.md
│   └── 2024-09-20.md
└── project-b/
    ├── 2023-11-10.md
    └── 2023-12-02.md
```

Run the command:

```sh
mdbyyear projects/project-a projects/project-b
```

Afterward, the files move into a year folder inside their own project folder:

```text
projects/
├── project-a/
│   └── 2024/
│       ├── 2024-06-15.md
│       └── 2024-09-20.md
└── project-b/
    └── 2023/
        ├── 2023-11-10.md
        └── 2023-12-02.md
```

### Handle destination conflicts

If the destination already contains a file with the same name, the existing
file is not overwritten and the source stays in place. For example, start with:

```text
project/
├── 2024/
│   └── 2024-06-15.md
└── 2024-06-15.md
```

Run the command:

```sh
mdbyyear project
```

The command reports the conflict, and the folder remains unchanged:

```text
project/
├── 2024/
│   └── 2024-06-15.md
└── 2024-06-15.md
```

## Development

Use the Makefile targets to install dependencies and run the tests:

```sh
make install
make test
```
