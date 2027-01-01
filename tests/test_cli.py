from datetime import date
from pathlib import Path

import pytest

from mdbyyear.cli import main


@pytest.mark.parametrize("option", ["-h", "--help"])
def test_python_help_exits_successfully(capsys, option):
    with pytest.raises(SystemExit) as error:
        main([option])

    assert error.value.code == 0
    output = capsys.readouterr().out
    assert "usage:" in output
    assert "-i, --include-current-year" in output
    assert "--include-current-year" in output
    assert "DATA_DIR [DATA_DIR ...]" in output


def test_python_cli_accepts_include_current_year_short_option(tmp_path, capsys):
    folder = tmp_path / "project"
    folder.mkdir()
    year = date.today().year
    source = folder / f"{year}-01-01.md"
    source.write_text("entry", encoding="utf-8")

    exit_code = main(["-i", str(folder)])

    assert exit_code == 0
    assert (folder / str(year) / source.name).exists()
    output = capsys.readouterr().out
    assert "Moved: 1" in output
    assert "Skipped current-year files:" not in output
    assert "Ignored Markdown files without matching year prefixes:" not in output


def test_python_cli_reports_skipped_and_ignored_counts_across_targets(tmp_path, capsys):
    year = date.today().year
    folders = [tmp_path / "project-a", tmp_path / "project-b"]
    for folder in folders:
        folder.mkdir()
        (folder / f"{year}-01-01.md").write_text("current", encoding="utf-8")
    (folders[0] / "notes.md").write_text("ignored", encoding="utf-8")

    exit_code = main([str(folder) for folder in folders])

    assert exit_code == 0
    output = capsys.readouterr().out
    assert "Moved: 0" in output
    assert "Skipped current-year files:" not in output
    assert "Ignored Markdown files without matching year prefixes:" not in output


def test_python_cli_processes_multiple_targets(tmp_path, capsys):
    folders = [tmp_path / "project-a", tmp_path / "project-b"]
    for folder, year in zip(folders, ["2024", "2023"]):
        folder.mkdir()
        (folder / f"{year}-06-15.md").write_text("entry", encoding="utf-8")

    exit_code = main([str(folder) for folder in folders])

    assert exit_code == 0
    assert "Moved: 2" in capsys.readouterr().out
    assert all(
        (folder / year / f"{year}-06-15.md").exists()
        for folder, year in zip(folders, ["2024", "2023"])
    )
