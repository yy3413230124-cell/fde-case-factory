"""Run a reproducible, browser-free API regression against the CAD case package."""
from __future__ import annotations

import argparse
import hashlib
import json
import socket
import subprocess
import sys
import time
import tempfile
import urllib.error
import urllib.request
from pathlib import Path


def request(base: str, path: str, method: str = "GET", body: dict | None = None):
    payload = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        base + path,
        data=payload,
        method=method,
        headers={"Content-Type": "application/json"} if payload is not None else {},
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as response:
            return response.status, response.read(), response.headers
    except urllib.error.HTTPError as error:
        return error.code, error.read(), error.headers


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def start_server(case_root: Path, db_path: Path):
    server_file = case_root / "product" / "server.py"
    if not server_file.is_file():
        raise FileNotFoundError(f"CAD server not found: {server_file}")
    port = free_port()
    process = subprocess.Popen(
        [sys.executable, str(server_file), "--db", str(db_path), "--port", str(port)],
        cwd=case_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    base = f"http://127.0.0.1:{port}"
    for _ in range(80):
        try:
            status, raw, _ = request(base, "/healthz")
            if status == 200 and json.loads(raw).get("storage") == "sqlite":
                return process, str(port)
        except (OSError, TimeoutError, urllib.error.URLError):
            pass
        if process.poll() is not None:
            output, _ = process.communicate(timeout=5)
            raise RuntimeError(f"CAD server exited before startup: {output}")
        time.sleep(0.15)
    process.terminate()
    try:
        output, _ = process.communicate(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()
        output, _ = process.communicate(timeout=5)
    raise RuntimeError(f"CAD server did not become ready: {output}")


def stop_server(process: subprocess.Popen) -> None:
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)


def run(case_root: Path) -> dict:
    checks: list[str] = []

    def ok(name: str, condition: bool) -> None:
        if not condition:
            raise AssertionError(f"CAD API check failed: {name}")
        checks.append(name)

    with tempfile.TemporaryDirectory(prefix="fde-m5-cad-api-") as temp:
        db_path = Path(temp) / "m5-regression.sqlite"
        process, port = start_server(case_root, db_path)
        base = "http://127.0.0.1:" + port
        try:
            status, raw, _ = request(base, "/healthz")
            ok("healthz", status == 200 and json.loads(raw)["storage"] == "sqlite")

            status, raw, _ = request(base, "/api/parts")
            parts = json.loads(raw).get("parts", [])
            ok("published catalog seed", status == 200 and len(parts) == 3 and all(p["status"] == "published" for p in parts))

            for value, expected in (("48", "fit"), ("47", "fit"), ("46", "conflict"), ("", "pending")):
                status, raw, _ = request(
                    base,
                    "/api/check?role=engineer",
                    "POST",
                    {"id": "BRG-200", "revision": 1, "shaft": "20", "housing": value, "width": "14"},
                )
                result = json.loads(raw)
                ok("check boundary " + (value or "empty"), status == 200 and result["status"] == expected)

            conflict = {
                "id": "BRG-200", "revision": 1, "shaft": "20", "housing": "46", "width": "14",
                "quantity": 2, "usage": "M5 regression test",
            }
            status, raw, _ = request(base, "/api/lock?role=engineer", "POST", conflict)
            refusal = json.loads(raw)
            ok("reject conflicting lock", status == 422 and refusal["assessment"]["status"] == "conflict")

            status, raw, _ = request(base, "/api/handoffs")
            ok("conflict creates no snapshot", status == 200 and json.loads(raw) == {"handoffs": []})

            accepted = {**conflict, "housing": "47"}
            status, raw, _ = request(base, "/api/lock?role=engineer", "POST", accepted)
            handoff = json.loads(raw)
            ok("lock valid boundary", status == 201 and handoff["id"] == "H-001")

            status, raw, _ = request(base, "/api/handoffs/H-001")
            ok("read handoff snapshot", status == 200 and json.loads(raw)["part"]["id"] == "BRG-200")

            status, raw, _ = request(base, "/api/handoffs/H-001.csv")
            csv_text = raw.decode("utf-8-sig")
            ok("export CSV snapshot", status == 200 and "H-001" in csv_text and "BRG-200" in csv_text)

            draft = {"id": "BRG-231", "name": "M5 draft part", "d": "20", "D": "44", "B": "12", "material": "steel"}
            status, _, _ = request(base, "/api/draft?role=engineer", "POST", draft)
            ok("engineer cannot create draft", status == 403)

            status, raw, _ = request(base, "/api/draft?role=admin", "POST", draft)
            created = json.loads(raw)
            ok("admin creates draft", status == 201 and created["status"] == "draft")

            status, raw, _ = request(base, "/api/parts?role=engineer")
            ok("engineer cannot see draft", status == 200 and all(p["id"] != "BRG-231" for p in json.loads(raw)["parts"]))

            status, raw, _ = request(base, "/api/parts?role=admin")
            ok("admin sees draft", status == 200 and any(p["id"] == "BRG-231" for p in json.loads(raw)["parts"]))

            status, raw, _ = request(base, "/api/publish?role=admin", "POST", {"id": "BRG-231", "revision": 1})
            published = json.loads(raw)
            ok("admin publishes draft", status == 200 and published["status"] == "published")

            status, raw, _ = request(base, "/api/parts?role=engineer")
            ok("engineer sees published part", status == 200 and any(p["id"] == "BRG-231" for p in json.loads(raw)["parts"]))
        finally:
            stop_server(process)

        process, port = start_server(case_root, db_path)
        try:
            status, raw, _ = request("http://127.0.0.1:" + port, "/api/handoffs/H-001")
            ok("SQLite restart persistence", status == 200 and json.loads(raw)["id"] == "H-001")
        finally:
            stop_server(process)

        return {
            "status": "PASS",
            "case_root": str(case_root.resolve()),
            "checks_passed": len(checks),
            "checks": checks,
            "database_sha256": hashlib.sha256(db_path.read_bytes()).hexdigest(),
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case-root", type=Path, required=True, help="Extracted CAD case package root")
    parser.add_argument("--output", type=Path, help="Optional JSON result path")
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
