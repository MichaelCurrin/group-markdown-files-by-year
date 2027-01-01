# Group Markdown Files by Year
> Organize year-prefixed Markdown files into year folders.

[![Windows](https://img.shields.io/badge/Windows-supported-0078D6?logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![macOS](https://img.shields.io/badge/macOS-supported-000000?logo=apple&logoColor=white)](https://www.apple.com/macos/)
[![Linux](https://img.shields.io/badge/Linux-supported-FCC624?logo=linux&logoColor=black)](https://www.linux.org/)
[![Python version](https://img.shields.io/badge/dynamic/toml?url=https%3A%2F%2Fraw.githubusercontent.com%2FMichaelCurrin%2Fgroup-markdown-files-by-year%2Fmain%2Fpyproject.toml&query=%24.tool.poetry.dependencies.python&label=Python&logo=python&logoColor=white&color=3776AB)](https://github.com/MichaelCurrin/group-markdown-files-by-year/blob/main/pyproject.toml)
[![Poetry](https://img.shields.io/badge/Poetry-managed-60A5FA?logo=poetry&logoColor=white)](https://python-poetry.org/)

- [Overview](#overview)
- [Examples](#examples)
  - [Organize one project folder](#organize-one-project-folder)
  - [Include the current year](#include-the-current-year)
  - [Organize multiple folders](#organize-multiple-folders)
- [Install](#install)
  - [Install from GitHub](#install-from-github)
  - [Install a local clone](#install-a-local-clone)
- [Usage](#usage)
- [Development](#development)
- [License](#license)


## Overview

Use `mdbyyear` to organize Markdown files in folders such as Obsidian vaults.
Install it with `pipx` first (see [Install](#install)), then run:

```sh
mdbyyear my_data
mdbyyear my_data my_data2
```

For each folder you pass, the command will:

1. Find Markdown files whose filenames start with a supported year prefix.
1. Create a folder for each year that needs one.
1. Move each file into its matching year folder.
1. Repeat for each project folder given.
1. Report conflicts and leave those files in place.

The CLI is written in Python and is intended to run on Windows, macOS, and
Linux. The project uses Poetry for packaging and development.


## Examples

The examples below show how the tool changes a collection of files.

> [!NOTE]
> Assume `2026` is the current year in this example, so files from `2026` are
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

## Development

See [Development](docs/development.md) for behavior details and development
commands.

## License

Licensed under [MIT](/LICENSE) by [MichaelCurrin](https://github.com/MichaelCurrin/).
