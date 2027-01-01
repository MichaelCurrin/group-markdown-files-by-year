from mdbyyear.core import organize_files


def test_moves_year_prefixed_files_and_leaves_other_files_untouched(tmp_path):
    (tmp_path / "2024-06-15.md").write_text("first", encoding="utf-8")
    suffix_file = tmp_path / "2024-09-20-extra.md"
    suffix_file.write_text("second", encoding="utf-8")
    space_suffix = tmp_path / "2024 test.md"
    space_suffix.write_text("space", encoding="utf-8")
    year_only = tmp_path / "2024.MD"
    year_only.write_text("year only", encoding="utf-8")
    invalid_calendar_date = tmp_path / "2024-02-30.md"
    invalid_calendar_date.write_text("date is not validated", encoding="utf-8")
    no_year_delimiter = tmp_path / "2024notes.md"
    no_year_delimiter.write_text("untouched", encoding="utf-8")
    no_date = tmp_path / "notes.md"
    no_date.write_text("untouched", encoding="utf-8")
    other_type = tmp_path / "2023-11-10.txt"
    other_type.write_text("untouched", encoding="utf-8")
    nested = tmp_path / "nested"
    nested.mkdir()
    nested_file = nested / "2023-12-02.md"
    nested_file.write_text("nested", encoding="utf-8")

    result = organize_files(tmp_path, current_year=2025)

    assert result.moved == 5
    assert result.conflicts == []
    assert (tmp_path / "2024" / "2024-06-15.md").read_text(encoding="utf-8") == "first"
    assert (tmp_path / "2024" / suffix_file.name).read_text(
        encoding="utf-8"
    ) == "second"
    assert (tmp_path / "2024" / space_suffix.name).read_text(
        encoding="utf-8"
    ) == "space"
    assert (tmp_path / "2024" / year_only.name).read_text(
        encoding="utf-8"
    ) == "year only"
    assert (tmp_path / "2024" / invalid_calendar_date.name).exists()
    assert no_year_delimiter.exists()
    assert no_date.exists()
    assert other_type.exists()
    assert nested_file.exists()


def test_current_year_is_skipped_unless_requested(tmp_path):
    current_files = [
        tmp_path / "2026-01-05.md",
        tmp_path / "2026-04-18.md",
    ]
    for current_file in current_files:
        current_file.write_text("current", encoding="utf-8")

    skipped = organize_files(tmp_path, current_year=2026)

    assert skipped.moved == 0
    assert all(current_file.exists() for current_file in current_files)

    included = organize_files(
        tmp_path,
        include_current_year=True,
        current_year=2026,
    )

    assert included.moved == 2
    assert all(
        (tmp_path / "2026" / current_file.name).exists()
        for current_file in current_files
    )


def test_multiple_explicit_targets_are_processed_independently(tmp_path):
    project_a = tmp_path / "project-a"
    project_a.mkdir()
    project_a_sources = [
        project_a / "2024-06-15.md",
        project_a / "2024-09-20.md",
    ]
    for source in project_a_sources:
        source.write_text("entry", encoding="utf-8")
    project_b = tmp_path / "project-b"
    project_b.mkdir()
    project_b_sources = [
        project_b / "2023-11-10.md",
        project_b / "2023-12-02.md",
    ]
    for source in project_b_sources:
        source.write_text("entry", encoding="utf-8")
    direct_file = tmp_path / "2023-11-10.md"
    direct_file.write_text("outside child", encoding="utf-8")
    nested_folder = project_a / "nested"
    nested_folder.mkdir()
    nested_file = nested_folder / "2023-12-02.md"
    nested_file.write_text("nested", encoding="utf-8")

    result = organize_files(project_a, project_b, current_year=2025)

    assert result.moved == 4
    assert all(
        (project_a / "2024" / source.name).exists() for source in project_a_sources
    )
    assert all(
        (project_b / "2023" / source.name).exists() for source in project_b_sources
    )
    assert direct_file.exists()
    assert nested_file.exists()


def test_existing_destination_is_reported_without_overwriting(tmp_path):
    source = tmp_path / "2024-06-15.md"
    source.write_text("source", encoding="utf-8")
    destination_folder = tmp_path / "2024"
    destination_folder.mkdir()
    destination = destination_folder / source.name
    destination.write_text("destination", encoding="utf-8")

    result = organize_files(tmp_path, current_year=2025)

    assert result.moved == 0
    assert result.conflicts == [destination]
    assert source.read_text(encoding="utf-8") == "source"
    assert destination.read_text(encoding="utf-8") == "destination"


def test_valid_years_outside_1900_to_2100_are_organized(tmp_path):
    sources = [tmp_path / "1899-12-31.md", tmp_path / "2101-01-01.md"]
    for source in sources:
        source.write_text("entry", encoding="utf-8")

    result = organize_files(tmp_path, current_year=2026)

    assert result.moved == 2
    assert all(
        (tmp_path / source.name[:4] / source.name).exists() for source in sources
    )


def test_non_directory_target_is_rejected(tmp_path):
    file_path = tmp_path / "file"
    file_path.write_text("not a folder", encoding="utf-8")

    try:
        organize_files(file_path)
    except NotADirectoryError as error:
        assert str(file_path) in str(error)
    else:
        raise AssertionError("Expected NotADirectoryError")
