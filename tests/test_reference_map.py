"""Validate references/source-map.csv format (offline, no network)."""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAP = ROOT / "references" / "source-map.csv"
FIELDS = ["source_id", "topic", "usage", "main_repo_path", "verification_note"]


def test_source_map_header_and_rows():
    with MAP.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == FIELDS, reader.fieldnames
        for row in reader:
            assert row["source_id"].strip(), "source_id must be non-empty"
            for field in FIELDS:
                assert field in row
