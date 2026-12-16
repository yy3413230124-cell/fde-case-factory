"""Browser-free live HTTP regression for the extracted QUOTELAB case package."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def request(base: str, path: str, method: str = "GET", body: dict | None = None):
    payload = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        base + path, data=payload, method=method,
        headers={"Content-Type": "application/json"} if payload is not None else {},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        raw = error.read()
        try:
            result = json.loads(raw)
        except (UnicodeDecodeError, json.JSONDecodeError):
            result = raw.decode("utf-8", errors="replace")
        return error.code, result


def run(case_root: Path) -> dict:
    if not (case_root / "backend" / "main.py").is_file():
        raise FileNotFoundError(f"QUOTELAB backend not found: {case_root}")
    checks = []

    def ok(name: str, condition: bool, detail=None) -> None:
        if not condition:
            raise AssertionError(f"QUOTELAB API check failed: {name}; detail={detail!r}")
        checks.append(name)

    with tempfile.TemporaryDirectory(prefix="fde-m5-quotelab-api-") as temp:
        database = Path(temp) / "m5-regression.sqlite"
        port = free_port()
        base = f"http://127.0.0.1:{port}"
        env = {**os.environ, "QUOTELAB_DB_PATH": str(database)}
        process = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "backend.main:app",
             "--host", "127.0.0.1", "--port", str(port)],
            cwd=case_root, env=env, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True,
        )
        try:
            for _ in range(100):
                try:
                    status, _ = request(base, "/api/health")
                    if status == 200:
                        break
                except (OSError, TimeoutError, urllib.error.URLError):
                    pass
                if process.poll() is not None:
                    output, _ = process.communicate(timeout=5)
                    raise RuntimeError(f"QUOTELAB server exited before startup: {output}")
                time.sleep(0.2)
            else:
                process.terminate()
                try:
                    output, _ = process.communicate(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    output, _ = process.communicate(timeout=5)
                raise RuntimeError(f"QUOTELAB server did not become ready: {output}")

            status, health = request(base, "/api/health")
            ok("health and 600 seeded RFQs", status == 200 and health["rfq_count"] == 600, health)
            status, overview = request(base, "/api/overview")
            ok("synthetic-data notice", status == 200 and overview["rfq_count"] == 600
               and "模拟数据" in overview["simulation_notice"])

            spec = {
                "material": "304", "process": "铣削", "finish": "镀锌",
                "tolerance": "精密", "volume_cm3": 120.0, "qty": 100,
                "low_conf_fields": ["process"],
            }
            status, rfq = request(base, "/api/rfqs", "POST", spec)
            ok("create user RFQ", status == 200 and rfq["source"] == "user_input", rfq)
            status, quote_result = request(
                base, "/api/quotes", "POST",
                {**spec, "rfq_id": rfq["id"], "model_key": "calibrated"},
            )
            ok("quote creates review task", status == 200 and quote_result["review_id"] is not None)
            review_id = quote_result["review_id"]
            original_rfq_id = quote_result["rfq"]["id"]
            original_quote_id = quote_result["quote"]["id"]
            original_rules_version = quote_result["quote"]["rules_version"]

            status, rules_result = request(base, "/api/rules")
            rules = rules_result["rules"]
            rules["hourly_rate"] += 3
            status, updated_rules = request(base, "/api/rules", "PUT", rules)
            ok("publish new rules version", status == 200
               and updated_rules["version"] != original_rules_version)

            status, rejected = request(
                base, f"/api/reviews/{review_id}/resolve", "POST",
                {"action": "revise", "reviewer": "M5 QA",
                 "reason": "check explicit manual label boundary",
                 "corrected_fields": {"tolerance": "普通"}, "use_for_training": True},
            )
            ok("reject training without confirmed price", status == 422, rejected)
            status, pending = request(base, "/api/reviews")
            ok("failed review remains pending", status == 200 and any(
                item["id"] == review_id and item["status"] == "待复核"
                for item in pending["items"]
            ))

            status, resolved = request(
                base, f"/api/reviews/{review_id}/resolve", "POST",
                {"action": "revise", "reviewer": "M5 QA",
                 "reason": "independently checked drawing and corrected tolerance",
                 "corrected_fields": {"tolerance": "普通"},
                 "confirmed_price": 123.45, "use_for_training": True},
            )
            ok("revision uses explicit manual label", status == 200
               and resolved["used_for_training"] is True and resolved["training_samples"] == 1)
            status, original_after = request(base, f"/api/rfqs/{original_rfq_id}")
            ok("original RFQ is not overwritten", status == 200
               and original_after["rfq"]["tolerance"] == "精密"
               and original_after["rfq"]["status"] == "人工复核完成")
            status, quote_list = request(base, "/api/quotes")
            quotes = quote_list["items"]
            original = next(item for item in quotes if item["id"] == original_quote_id)
            revised = next(item for item in quotes if item["id"] == resolved["result_quote_id"])
            ok("revision reuses original rules snapshot",
               original["rules_version"] == original_rules_version
               and revised["rules_version"] == original_rules_version
               and revised["unit_price"] == 123.45)

            status, candidate = request(base, "/api/models/train", "POST", {"base_sample_count": 80})
            ok("candidate training remains inactive", status == 200
               and candidate["active"] is False and candidate["sample_count"] == 81)
            status, models = request(base, "/api/models")
            active = [item for item in models["items"] if item["active"]]
            ok("candidate does not auto-activate", status == 200 and len(active) == 1
               and active[0]["version"] == updated_rules["model_version"]
               and any(item["version"] == candidate["version"] and not item["active"]
                       for item in models["items"]))

            return {
                "status": "PASS", "checks_passed": len(checks), "checks": checks,
                "database_sha256": hashlib.sha256(database.read_bytes()).hexdigest(),
                "candidate": candidate["version"],
                "candidate_comparison": candidate["comparison"],
            }
        finally:
            process.terminate()
            try:
                process.wait(timeout=8)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case-root", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run(args.case_root.resolve())
    encoded = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
