"""Validate private, completed fieldwork logs without putting sensitive records in the repository.

Usage: python scripts/validate_external_evidence.py C:/secure/marginladder-evidence
The directory is deliberately outside this repository. This tool validates only
schema and evidence completeness; it never turns a result into a business claim.
"""
from __future__ import annotations

import argparse
import csv
from datetime import date
from pathlib import Path

SCHEMAS: dict[str, tuple[tuple[str, ...], tuple[str, ...], str]] = {
    "discovery_interview_log.csv": (
        ("participant_code", "role_category", "workflow_exposure", "consent_reference", "session_date", "evidence_type", "workflow_stage", "neutral_finding", "frequency", "impact", "workaround", "counterexample", "confidence", "requirement_ids", "follow_up", "reviewer"),
        ("participant_code", "role_category", "consent_reference", "session_date", "evidence_type", "neutral_finding", "confidence", "reviewer"),
        "session_date",
    ),
    "usability_session_log.csv": (
        ("session_code", "role_category", "build_id", "consent_reference", "session_date", "task_id", "task_description", "attempted", "completed_without_help", "time_on_task_seconds", "error_or_friction", "critical_control_failure", "evidence_reference", "severity", "design_change", "owner", "retest_status"),
        ("session_code", "role_category", "build_id", "consent_reference", "session_date", "task_id", "attempted", "completed_without_help", "evidence_reference", "severity"),
        "session_date",
    ),
    "uat_execution_log.csv": (
        ("test_id", "build_version", "environment", "tester_role", "test_date", "preconditions_met", "expected_result", "actual_result", "status", "evidence_reference", "defect_id", "severity", "defect_owner", "retest_date", "retest_result", "sign_off_reference"),
        ("test_id", "build_version", "environment", "tester_role", "test_date", "preconditions_met", "expected_result", "actual_result", "status", "evidence_reference", "severity"),
        "test_date",
    ),
    "rfq_monthly_actuals.csv": (
        ("period", "metric", "category", "budget", "actual", "source_system", "source_reference", "extract_date", "prepared_by", "reviewed_by", "reconciliation_status", "notes"),
        ("period", "metric", "actual", "source_system", "source_reference", "extract_date", "prepared_by", "reviewed_by", "reconciliation_status"),
        "extract_date",
    ),
}
PLACEHOLDERS = {"", "-", "n/a", "na", "tbd", "todo", "sample", "fake", "unknown"}


def _is_date(value: str) -> bool:
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def validate_bundle(directory: Path) -> list[str]:
    """Return actionable schema/completeness errors for a private evidence bundle."""
    errors: list[str] = []
    for filename, (headers, required, date_column) in SCHEMAS.items():
        path = directory / filename
        if not path.is_file():
            errors.append(f"{filename}: missing")
            continue
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if tuple(reader.fieldnames or ()) != headers:
                errors.append(f"{filename}: headers must exactly match the approved template")
                continue
            rows = list(reader)
        if not rows:
            errors.append(f"{filename}: contains no completed evidence rows")
            continue
        for row_number, row in enumerate(rows, start=2):
            for field in required:
                if str(row.get(field, "")).strip().lower() in PLACEHOLDERS:
                    errors.append(f"{filename}:{row_number}: {field} is required and cannot be a placeholder")
            if not _is_date(str(row.get(date_column, "")).strip()):
                errors.append(f"{filename}:{row_number}: {date_column} must use YYYY-MM-DD")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a private MarginLadder field-evidence bundle.")
    parser.add_argument("evidence_directory", type=Path, help="Private directory containing four completed CSV logs")
    args = parser.parse_args()
    errors = validate_bundle(args.evidence_directory)
    if errors:
        print("Evidence bundle is not ready to support validation claims:")
        print(*[f"- {error}" for error in errors], sep="\n")
        return 1
    print("Evidence bundle schema and minimum completeness checks passed.")
    print("Review findings and approval authority before changing any claim from Assumption to Observed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
