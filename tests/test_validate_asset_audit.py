import copy
import unittest

from scripts.validate_asset_audit import validate_audit_data


def valid_records():
    blob = "a" * 40
    digest = "b" * 64
    provenance_digest = "c" * 64
    manifest = {
        "status": "verified",
        "assets": [
            {
                "asset_id": "asset-001",
                "source_type": "github",
                "source_repository": "owner/source",
                "source_branch": "main",
                "source_commit": "d" * 40,
                "source_path": "docs/source.md",
                "target_path": "references/source.md",
                "source_git_blob_sha": blob,
                "target_git_blob_sha": blob,
                "source_sha256": digest,
                "target_sha256": digest,
                "size_bytes": 123,
                "migration_status": "verified",
            }
        ],
    }
    hash_audit = {
        "summary": {
            "asset_records": 1,
            "unique_asset_ids": 1,
            "unique_target_paths": 1,
            "source_destination_git_blob_matches": 1,
            "source_destination_byte_sizes_match": 1,
            "sha256_values_matching_after_repair": 1,
        }
    }
    provenance_report = {
        "summary": {"checked": 1, "match": 1, "mismatch": 0},
        "migration_integrity": {
            "assets_checked": 1,
            "source_blob_matches": 1,
            "destination_blob_matches": 1,
            "source_destination_sha256_matches": 1,
            "byte_size_matches": 1,
        },
        "files": [
            {
                "status": "MATCH",
                "claimed_sha256": provenance_digest,
                "recomputed_sha256": provenance_digest,
            }
        ],
    }
    return manifest, hash_audit, provenance_report


class AssetAuditValidatorTests(unittest.TestCase):
    def test_valid_records_pass(self):
        self.assertEqual(validate_audit_data(*valid_records()), [])

    def test_duplicate_asset_id_is_rejected(self):
        manifest, hashes, provenance = valid_records()
        duplicate = copy.deepcopy(manifest["assets"][0])
        duplicate["target_path"] = "references/another.md"
        manifest["assets"].append(duplicate)
        self.assertTrue(any("asset_id values must be unique" in e for e in validate_audit_data(manifest, hashes, provenance)))

    def test_source_target_hash_mismatch_is_rejected(self):
        manifest, hashes, provenance = valid_records()
        manifest["assets"][0]["target_sha256"] = "e" * 64
        self.assertTrue(any("source_sha256 differs" in e for e in validate_audit_data(manifest, hashes, provenance)))

    def test_malformed_hash_is_rejected(self):
        manifest, hashes, provenance = valid_records()
        manifest["assets"][0]["source_sha256"] = "not-a-sha256"
        self.assertTrue(any("source_sha256 must be" in e for e in validate_audit_data(manifest, hashes, provenance)))

    def test_unverified_asset_is_rejected(self):
        manifest, hashes, provenance = valid_records()
        manifest["assets"][0]["migration_status"] = "candidate"
        self.assertTrue(any("migration_status must be 'verified'" in e for e in validate_audit_data(manifest, hashes, provenance)))

    def test_audit_summary_mismatch_is_rejected(self):
        manifest, hashes, provenance = valid_records()
        hashes["summary"]["asset_records"] = 2
        self.assertTrue(any("summary.asset_records must equal 1" in e for e in validate_audit_data(manifest, hashes, provenance)))

    def test_provenance_mismatch_is_rejected(self):
        manifest, hashes, provenance = valid_records()
        provenance["summary"]["mismatch"] = 1
        self.assertTrue(any("all provenance fileSha256 claims must match" in e for e in validate_audit_data(manifest, hashes, provenance)))

    def test_git_blob_mismatch_is_rejected(self):
        manifest, hashes, provenance = valid_records()
        manifest["assets"][0]["target_git_blob_sha"] = "f" * 40
        self.assertTrue(any("source and target Git blob SHAs differ" in e for e in validate_audit_data(manifest, hashes, provenance)))


if __name__ == "__main__":
    unittest.main()
