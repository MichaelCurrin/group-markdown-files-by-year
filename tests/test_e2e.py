"""End-to-end tests for the mdbyyear command-line module.

These tests run ``python -m mdbyyear`` and verify that actual Markdown files
are moved across directories while conflicts and ignored files remain in place.
"""

import subprocess
import sys
from datetime import date
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    """Run mdbyyear as a Python module and return its completed process."""

    return subprocess.run(
        [sys.executable, "-m", "mdbyyear", *args],
        cwd=PROJECT_ROOT,
        capture_output=True,
        check=False,
        text=True,
    )


def test_cli_end_to_end_organizes_multiple_folders_and_reports_results(
    tmp_path,
):
    """Verify multi-folder organization, conflict reporting, and current-year handling."""

    current_year = date.today().year
    previous_year = current_year - 1
    conflict_year = current_year - 2

    first_folder = tmp_path / "project-a"
    second_folder = tmp_path / "project-b"
    first_folder.mkdir()
    second_folder.mkdir()

    hyphen_file = first_folder / f"{previous_year}-01-02.md"
    space_file = first_folder / f"{previous_year} note.md"
    current_year_file = first_folder / f"{current_year}.md"
    conflict_source = first_folder / f"{conflict_year}-06-01.md"
    nonmatching_file = first_folder / "notes.md"
    invalid_prefix_file = first_folder / "2024notes.md"
    non_markdown_file = first_folder / f"{previous_year}-02-03.txt"
    for path in (
        hyphen_file,
        space_file,
        current_year_file,
        conflict_source,
        nonmatching_file,
        invalid_prefix_file,
        non_markdown_file,
    ):
        path.write_text(path.name, encoding="utf-8")

    nested_folder = first_folder / "nested"
    nested_folder.mkdir()
    nested_file = nested_folder / f"{previous_year}-03-04.md"
    nested_file.write_text("nested", encoding="utf-8")

    conflict_folder = first_folder / str(conflict_year)
    conflict_folder.mkdir()
    conflict_destination = conflict_folder / conflict_source.name
    conflict_destination.write_text("existing destination", encoding="utf-8")

    second_file = second_folder / f"{conflict_year}-10-11.md"
    second_file.write_text("second project", encoding="utf-8")

    result = run_cli(str(first_folder), str(second_folder))

    assert result.returncode == 0
    assert result.stderr == ""
    assert result.stdout == (
        f"Moved: 3\n"
        "Conflict (destination exists; source left in place): "
        f"{conflict_destination}\n"
    )
    assert (first_folder / str(previous_year) / hyphen_file.name).exists()
    assert (first_folder / str(previous_year) / space_file.name).exists()
    assert (second_folder / str(conflict_year) / second_file.name).exists()
    assert current_year_file.exists()
    assert conflict_source.read_text(encoding="utf-8") == conflict_source.name
    assert conflict_destination.read_text(encoding="utf-8") == "existing destination"
    assert nonmatching_file.exists()
    assert invalid_prefix_file.exists()
    assert non_markdown_file.exists()
    assert nested_file.exists()

    include_current_year_result = run_cli(
        "--include-current-year",
        str(first_folder),
    )

    assert include_current_year_result.returncode == 0
    assert include_current_year_result.stderr == ""
    assert include_current_year_result.stdout == (
        "Moved: 1\n"
        "Conflict (destination exists; source left in place): "
        f"{conflict_destination}\n"
    )
    assert (first_folder / str(current_year) / current_year_file.name).exists()
    assert conflict_source.read_text(encoding="utf-8") == conflict_source.name
    assert conflict_destination.read_text(encoding="utf-8") == "existing destination"
