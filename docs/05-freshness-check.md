# Hourly read-only freshness check

The check runs hourly and compares:

- newest complete Wazuh alert timestamp
- newest matching Graylog/index document timestamp
- Fluent Bit saved offset for the current alert file
- unread bytes
- recent tail errors, when journal access is available

A five-minute timestamp-lag threshold is a reasonable starting point for a small lab. If the first snapshot looks stale, recheck once after a short delay to avoid a transient race.

## Reporting behavior

- Quiet when fresh.
- Alert on the first stale transition.
- Label `check_failed` separately; a failed check is not proof that forwarding is stale.
- Report recovery or a materially changed failure.
- Remind periodically if the same state persists, rather than sending the same message every hour.
- Never auto-repair, restart a service, reset state, replay history, or generate a synthetic event.

## Example script

See [`examples/freshness_check.py`](../examples/freshness_check.py). It is intentionally configuration-driven:

| Variable | Purpose |
|---|---|
| `WAZUH_ALERTS_PATH` | Alert file; defaults to the standard Wazuh path |
| `FLUENT_BIT_DB_PATH` | Fluent Bit tail database |
| `SEARCH_BASE_URL` | Local search API base URL |
| `SEARCH_INDEX_PATTERN` | Graylog/index pattern, rotation-safe if supported |
| `SEARCH_TIMESTAMP_FIELD` | Indexed alert timestamp field |
| `SEARCH_CERT_PATH`, `SEARCH_KEY_PATH` | Optional client certificate and key |
| `MAX_LAG_SECONDS` | Staleness threshold |
| `RECHECK_DELAY_SECONDS` | Delay before one stale recheck |

Do not commit real values, certificates, keys, or credentials. Run the script with the least privilege that can read the alert file, tail database, journal, and search API.

Exit codes:

- `0`: fresh
- `1`: stale
- `2`: check could not run

An hourly schedule plus a five-minute threshold means detection can take about an hour. Choose cadence from the maximum blindness your operation can tolerate.
