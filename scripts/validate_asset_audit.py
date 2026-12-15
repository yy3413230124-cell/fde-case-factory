#!/usr/bin/env python3
"""Validate consistency of the committed historical-asset audit records.

This checks the audit manifest and its committed verification reports. It does
not fetch source repositories or independently recompute file hashes.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

HASH_SUMMARY_EXPECTATIONS = (
    "asset_records",
    "unique_asset_ids",
    "unique_target_paths",
    "source_destination_git_blob_matches",
    "source_destination_byte_sizes_match",
    "sha256_values_matching_after_repair",
)


def validate_audit_data(
    manifest: dict[str, Any],
    hash_audit: dict[str, Any],
    provenance_report: dict[str, Any],
) -> list[str]:
    errors: list[str] = []
    assets = manifest.get("assets")

    if manifest.get("status") != "verified":
        errors.append("manifest.status must be 'verified'")
    if not isinstance(assets, list) or not assets:
        return errors + ["manifest.assets must be a non-empty array"]

    asset_ids: list[str] = []
    target_paths: list[str] = []

    required = (
        "asset_id",
        "source_type",
        "source_repository",
        "source_branch",
        "source_commit",
        "source_path",
        "target_path",
        "source_sha256",
        "target_sha256",
        "size_bytes",
        "migration_status",
    )

    for index, asset in enumerate(assets):
        prefix = f"assets[{index}]"
        if not isinstance(asset, dict):
            errors.append(f"{prefix} must be an object")
            continue

        for field in required:
            value = asset.get(field)
            if value is None or (isinstance(value, str) and not value.strip()):
                errors.append(f"{prefix}.{field} is required")

        asset_id = asset.get("asset_id")
        target_path = asset.get("target_path")
        if isinstance(asset_id, str) and asset_id:
            asset_ids.append(asset_id)
        if isinstance(target_path, str) and target_path:
            target_paths.append(target_path)

        source_hash = asset.get("source_sha256")
        target_hash = asset.get("target_sha256")
        if not isinstance(source_hash, str) or not SHA256_RE.fullmatch(source_hash):
            errors.append(f"{prefix}.source_sha256 must be 64 lowercase hex characters")
        if not isinstance(target_hash, str) or not SHA256_RE.fullmatch(target_hash):
            errors.append(f"{prefix}.target_sha256 must be 64 lowercase hex characters")
        if isinstance(source_hash, str) and isinstance(target_hash, str) and source_hash != target_hash:
            errors.append(f"{prefix} source_sha256 differs from target_sha256")

        source_type = asset.get("source_type")
        source_blob = asset.get("source_git_blob_sha")
        target_blob = asset.get("target_git_blob_sha")
        if source_type == "github":
            if not isinstance(source_blob, str) or not SHA1_RE.fullmatch(source_blob):
                errors.append(f"{prefix}.source_git_blob_sha must be a Git SHA-1")
            if not isinstance(target_blob, str) or not SHA1_RE.fullmatch(target_blob):
                errors.append(f"{prefix}.target_git_blob_sha must be a Git SHA-1")
        if source_blob and target_blob and source_blob != target_blob:
            errors.append(f"{prefix} source and target Git blob SHAs differ")

        size = asset.get("size_bytes")
        if not isinstance(size, int) or isinstance(size, bool) or size < 0:
            errors.append(f"{prefix}.size_bytes must be a non-negative integer")
        if asset.get("migration_status") != "verified":
            errors.append(f"{prefix}.migration_status must be 'verified'")

    if len(asset_ids) != len(set(asset_ids)):
        errors.append("asset_id values must be unique")
    if len(target_paths) != len(set(target_paths)):
        errors.append("target_path values must be unique")

    count = len(assets)
    hash_summary = hash_audit.get("summary", {})
    for key in HASH_SUMMARY_EXPECTATIONS:
        if hash_summary.get(key) != count:
            errors.append(f"asset-sha256-audit summary.{key} must equal {count}")

    provenance_summary = provenance_report.get("summary", {})
    checked = provenance_summary.get("checked")
    matches = provenance_summary.get("match")
    mismatches = provenance_summary.get("mismatch")
    if not isinstance(checked, int) or checked < 0:
        errors.append("provenance summary.checked must be a non-negative integer")
    if matches != checked or mismatches != 0:
        errors.append("all provenance fileSha256 claims must match (match == checked, mismatch == 0)")

    integrity = provenance_report.get("migration_integrity", {})
    for key in (
        "assets_checked",
        "source_blob_matches",
        "destination_blob_matches",
        "source_destination_sha256_matches",
        "byte_size_matches",
    ):
        if integrity.get(key) != count:
            errors.append(f"provenance migration_integrity.{key} must equal {count}")

    provenance_files = provenance_report.get("files", [])
    if not isinstance(provenance_files, list) or len(provenance_files) != checked:
        errors.append("provenance files array length must equal summary.checked")
    else:
        for index, item in enumerate(provenance_files):
            if item.get("status") != "MATCH":
                errors.append(f"provenance files[{index}].status must be MATCH")
            claimed = item.get("claimed_sha256")
            recomputed = item.get("recomputed_sha256")
            if (
                not isinstance(claimed, str)
                or not SHA256_RE.fullmatch(claimed)
                or claimed != recomputed
            ):
                errors.append(f"provenance files[{index}] SHA-256 claim does not match")

    return errors


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Factory repository root (defaults to the parent of scripts/)",
    )
    args = parser.parse_args()
    audit_dir = args.root / "docs" / "audit"

    try:
        manifest = load_json(audit_dir / "asset-manifest.json")
        hash_audit = load_json(audit_dir / "asset-sha256-audit.json")
        provenance = load_json(audit_dir / "provenance-integrity-report.json")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: unable to load audit records: {exc}", file=sys.stderr)
        return 2

    errors = validate_audit_data(manifest, hash_audit, provenance)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(
        "OK: "
        f"{len(manifest['assets'])} migration records; unique IDs and target paths; "
        "source/destination SHA-256, Git blob SHA and byte-size records agree; "
        f"{provenance['summary']['match']}/{provenance['summary']['checked']} "
        "embedded provenance claims match."
    )
    print("NOTE: this validates committed audit records; it does not fetch source files or recompute their hashes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
