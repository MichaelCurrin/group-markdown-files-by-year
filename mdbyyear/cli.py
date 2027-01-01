"""Command-line interface."""

import argparse
import sys
from pathlib import Path

from .core import organize_files


def main(argv: list[str] | None = None) -> int:
    """Run the command-line organizer."""

    parser = argparse.ArgumentParser(
        description="Move year-prefixed Markdown files into year subfolders."
    )
    parser.add_argument(
        "targets",
        metavar="DATA_DIR",
        nargs="+",
        type=Path,
        help="One or more data folders to organize.",
    )
    parser.add_argument(
        "-i",
        "--include-current-year",
        action="store_true",
        help="Organize files from the current year too.",
    )
    args = parser.parse_args(argv)

    try:
        result = organize_files(
            *args.targets,
            include_current_year=args.include_current_year,
        )
    except OSError as error:
        print(f"Error organizing files: {error}", file=sys.stderr)
        return 1

    print(f"Moved: {result.moved}")
    for conflict in result.conflicts:
        print(f"Conflict (destination exists; source left in place): {conflict}")
    return 0
