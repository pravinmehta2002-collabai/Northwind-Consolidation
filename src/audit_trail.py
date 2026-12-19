
"""Create a source and output integrity manifest for each report run."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


from src.config import (
    INPUT_DIR,
    OUTPUT_DIR,
    REPORTING_YEAR,
    PRESENTATION_CURRENCY,
    SOURCE_FILES,
)


def calculate_sha256(file_path: Path) -> str:
    """Return the SHA-256 hash of a file."""
    digest = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def get_file_metadata(file_path: Path, base_dir: Path) -> dict:
    """Return file identity, size and integrity hash."""
    return {
        "file": str(file_path.relative_to(base_dir)),
        "size_bytes": file_path.stat().st_size,
        "sha256": calculate_sha256(file_path),
    }


def write_audit_manifest(
    result: dict,
    generated_files: list[str],
) -> Path:
    """Write a reproducibility and file-integrity manifest.

    This manifest records execution and file integrity only.
    It does not represent accounting approval or journal posting.
    """

    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)

    source_files = []

    for source_name, filename in SOURCE_FILES.items():
        source_path = Path(INPUT_DIR) / filename

        if not source_path.is_file():
            raise FileNotFoundError(
                f"Audit manifest cannot find source file: {source_path}"
            )

        metadata = get_file_metadata(source_path, Path(INPUT_DIR))
        metadata["source_key"] = source_name
        source_files.append(metadata)

    output_metadata = []

    for filename in generated_files:
        output_path = output_dir / filename

        if not output_path.is_file():
            raise FileNotFoundError(
                f"Expected generated report not found: {output_path}"
            )

        output_metadata.append(
            get_file_metadata(output_path, output_dir)
        )

    manifest = {
        "manifest_version": "1.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "reporting_year": REPORTING_YEAR,
        "presentation_currency": PRESENTATION_CURRENCY,
        "workflow_status": result["status"],
        "posting_status": result["posting_status"],
        "accounting_approval_claimed": False,
        "source_file_count": len(source_files),
        "source_files": source_files,
        "output_file_count": len(output_metadata),
        "output_files": output_metadata,
        "record_counts": {
            "adjusted_trial_balance_rows": len(
                result["adjusted_trial_balance"]
            ),
            "translated_trial_balance_rows": len(
                result["translated_trial_balance"]
            ),
            "translation_exception_rows": len(
                result["translation_exceptions"]
            ),
            "validation_clear_journals_included": result[
                "validation_clear_journal_count"
            ],
            "proposed_journals": result["proposed_journal_count"],
            "proposed_journal_lines": len(result["proposed_journals"]),
            "data_quality_issues": len(result["data_quality_issues"]),
        },
    }

    manifest_path = output_dir / "audit_manifest.json"

    with manifest_path.open("w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=4)

    return manifest_path
