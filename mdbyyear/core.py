"""File selection and move logic."""

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

YEAR_PREFIX_RE = re.compile(r"^(?P<year>\d{4})(?:[- ]|(?=\.md$))", re.IGNORECASE)


@dataclass
class OrganizationResult:
    """Summarize file organization results."""

    moved: int = 0
    conflicts: list[Path] = field(default_factory=list)


def _file_year(path: Path) -> int | None:
    """Return a year marked at the start of a Markdown filename."""

    if path.suffix.lower() != ".md":
        return None

    match = YEAR_PREFIX_RE.match(path.name)
    if match is None:
        return None

    year = int(match.group("year"))
    return year if year > 0 else None


def _organize_folder(
    folder: Path,
    *,
    current_year: int,
    include_current_year: bool,
) -> OrganizationResult:
    """Organize matching Markdown files directly inside one folder."""

    result = OrganizationResult()
    files_by_year: dict[int, list[Path]] = {}
    for source in sorted(folder.iterdir()):
        if not source.is_file():
            continue

        year = _file_year(source)
        if year is None:
            continue

        if year == current_year and not include_current_year:
            continue

        files_by_year.setdefault(year, []).append(source)

    files_to_move = sorted(
        (
            (source, year)
            for year, sources in files_by_year.items()
            for source in sources
        ),
        key=lambda item: item[0],
    )
    planned_moves: list[tuple[Path, Path]] = []
    for source, year in files_to_move:
        destination_folder = folder / str(year)
        destination = destination_folder / source.name
        if destination.exists() or destination.is_symlink():
            result.conflicts.append(destination)
            continue
        planned_moves.append((source, destination))

    created_folders: set[Path] = set()
    for _, destination in planned_moves:
        destination_folder = destination.parent
        if destination_folder not in created_folders:
            destination_folder.mkdir(exist_ok=True)
            created_folders.add(destination_folder)

    for source, destination in planned_moves:
        if destination.exists() or destination.is_symlink():
            result.conflicts.append(destination)
            continue
        source.rename(destination)
        result.moved += 1

    return result


def organize_files(
    *targets: Path,
    include_current_year: bool = False,
    current_year: int | None = None,
) -> OrganizationResult:
    """Organize year-prefixed Markdown files in one or more data folders."""
    if not targets:
        raise ValueError("At least one target folder is required.")

    for folder in targets:
        if not folder.is_dir():
            raise NotADirectoryError(f"Target is not a directory: {folder}")

    year_now = current_year if current_year is not None else date.today().year
    total = OrganizationResult()
    for folder in targets:
        result = _organize_folder(
            folder,
            current_year=year_now,
            include_current_year=include_current_year,
        )
        total.moved += result.moved
        total.conflicts.extend(result.conflicts)

    return total
