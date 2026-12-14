#!/usr/bin/env python3
"""Read-only Wazuh -> Fluent Bit -> Graylog/index freshness check.

Environment-specific values come from environment variables. Exit codes:
0 fresh, 1 stale, 2 check could not run. This script never repairs or
restarts anything and prints no credentials.
"""

import json
import os
import sqlite3
import subprocess
import time
from datetime import datetime, timezone
from urllib.parse import quote

ALERTS = os.environ.get("WAZUH_ALERTS_PATH", "/var/ossec/logs/alerts/alerts.json")
DB = os.environ.get("FLUENT_BIT_DB_PATH", "")
SEARCH_BASE_URL = os.environ.get("SEARCH_BASE_URL", "").rstrip("/")
INDEX_PATTERN = os.environ.get("SEARCH_INDEX_PATTERN", "")
TIMESTAMP_FIELD = os.environ.get("SEARCH_TIMESTAMP_FIELD", "timestamp_utc")
CERT = os.environ.get("SEARCH_CERT_PATH", "")
KEY = os.environ.get("SEARCH_KEY_PATH", "")
MAX_LAG_SECONDS = int(os.environ.get("MAX_LAG_SECONDS", "300"))
RECHECK_DELAY = int(os.environ.get("RECHECK_DELAY_SECONDS", "10"))


def parse_timestamp(value):
    return datetime.fromisoformat(
        value.replace("+0000", "+00:00").replace("Z", "+00:00")
    )


def classify(lag_seconds, max_lag_seconds=MAX_LAG_SECONDS):
    return "fresh" if lag_seconds <= max_lag_seconds else "stale"


def require_configuration():
    missing = [
        name
        for name, value in (
            ("FLUENT_BIT_DB_PATH", DB),
            ("SEARCH_BASE_URL", SEARCH_BASE_URL),
            ("SEARCH_INDEX_PATTERN", INDEX_PATTERN),
        )
        if not value
    ]
    if missing:
        raise ValueError("missing environment variables: " + ", ".join(missing))


def last_alert(path=ALERTS):
    with open(path, "rb") as handle:
        handle.seek(0, 2)
        end = handle.tell()
        handle.seek(max(0, end - 262144))
        lines = [line for line in handle.read().split(b"\n") if line.strip()]
    for line in reversed(lines):
        try:
            return json.loads(line), end
        except json.JSONDecodeError:
            continue
    raise ValueError("no complete alert line found")


def fluent_row(alerts_path=ALERTS, db_path=DB):
    inode = os.stat(alerts_path).st_ino
    connection = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        columns = [row[1] for row in connection.execute("PRAGMA table_info(in_tail_files)")]
        query = "select offset, inode" + (", name" if "name" in columns else "") + " from in_tail_files"
        rows = connection.execute(query).fetchall()
    finally:
        connection.close()
    for row in rows:
        if row[1] == inode:
            return row[0], row[1]
    if "name" in columns:
        for row in rows:
            if row[2] == alerts_path:
                return row[0], row[1]
    if len(rows) == 1:
        return rows[0][0], rows[0][1]
    raise ValueError("no unambiguous Fluent Bit row for the current alert file")


def indexed_newest():
    query = {
        "size": 1,
        "sort": [{"timestamp": {"order": "desc"}}],
        "query": {"match_all": {}},
        "_source": [TIMESTAMP_FIELD, "id"],
    }
    command = ["curl", "--fail", "--silent", "--show-error"]
    if CERT:
        command += ["--cert", CERT]
    if KEY:
        command += ["--key", KEY]
    pattern = quote(INDEX_PATTERN, safe="*_-")
    command += [
        "-H", "Content-Type: application/json", "-X", "GET",
        f"{SEARCH_BASE_URL}/{pattern}/_search?ignore_unavailable=true",
        "-d", json.dumps(query),
    ]
    output = subprocess.run(command, capture_output=True, text=True, timeout=20, check=True)
    hits = json.loads(output.stdout)["hits"]["hits"]
    return hits[0]["_source"] if hits else None


def tail_errors():
    try:
        output = subprocess.run(
            ["journalctl", "-u", os.environ.get("FLUENT_BIT_UNIT", "fluent-bit"),
             "--since", "-70 minutes", "--no-pager", "-q"],
            capture_output=True, text=True, timeout=15,
        )
        errors = [
            line for line in output.stdout.splitlines()
            if "in_tail" in line and ("error" in line.lower() or "errno" in line.lower())
        ]
        return len(errors)
    except Exception:
        return None


def snapshot():
    require_configuration()
    alert, size = last_alert()
    offset, _inode = fluent_row()
    indexed = indexed_newest()
    result = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "wazuh_newest": alert["timestamp"],
        "fluent_offset": offset,
        "file_size": size,
        "unread_bytes": size - offset,
        "max_lag_seconds": MAX_LAG_SECONDS,
    }
    if not indexed:
        return {**result, "status": "stale", "reason": "index_empty"}
    lag = (
        parse_timestamp(alert["timestamp"])
        - parse_timestamp(indexed[TIMESTAMP_FIELD])
    ).total_seconds()
    return {
        **result,
        "status": classify(lag),
        "indexed_newest": indexed[TIMESTAMP_FIELD],
        "lag_seconds": lag,
    }


def main():
    try:
        result = snapshot()
        if result["status"] == "stale" and RECHECK_DELAY:
            time.sleep(RECHECK_DELAY)
            result = snapshot()
            result["rechecked_after_seconds"] = RECHECK_DELAY
        result["in_tail_errors_last_70m"] = tail_errors()
        print(json.dumps(result, indent=2))
        return 0 if result["status"] == "fresh" else 1
    except Exception as error:
        print(json.dumps({
            "status": "check_failed",
            "checked_at": datetime.now(timezone.utc).isoformat(),
            "error": f"{type(error).__name__}: {error}",
        }, indent=2))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
