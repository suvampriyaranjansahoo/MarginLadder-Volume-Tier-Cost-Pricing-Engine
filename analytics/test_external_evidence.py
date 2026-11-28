import csv

from scripts.validate_external_evidence import SCHEMAS, validate_bundle


def _valid_row(headers: tuple[str, ...], date_column: str) -> dict[str, str]:
    row = {header: "evidence-01" for header in headers}
    row[date_column] = "2026-11-29"
    return row


def test_validate_bundle_accepts_complete_private_logs(tmp_path):
    for filename, (headers, _, date_column) in SCHEMAS.items():
        with (tmp_path / filename).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=headers)
            writer.writeheader()
            writer.writerow(_valid_row(headers, date_column))

    assert validate_bundle(tmp_path) == []


def test_validate_bundle_rejects_missing_or_placeholder_evidence(tmp_path):
    assert any("missing" in error for error in validate_bundle(tmp_path))
