# Forwarding incident: the dead inotify tail

## Summary

A detection-rule deployment restarted the Wazuh manager. Later that day, a benign high-level alert appeared in Wazuh but not Graylog. Fluent Bit, which tailed the Wazuh alert file, still showed as active.

## Root cause

During the manager restart, the standard Wazuh alert path was unlinked and relinked to the same daily file. Fluent Bit retained an invalidated inotify watch and a deleted directory entry. Its saved offset stopped exactly at the end of the last document Graylog had received, while the alert file continued to grow. Repeated tail “no such file or directory” errors began immediately after the restart.

Ruled out by evidence:

- Graylog health and input availability
- Network reachability
- File permissions and disk capacity
- Malformed JSON in the missed window
- Daily rotation itself, which had worked earlier
- Buffer or long-line failure

## Repair

Configuration and forwarder state were backed up first. One line was added to the single-file tail input:

```ini
Inotify_Watcher false
```

That switches the tail to stat polling. A Fluent Bit dry run passed, and only Fluent Bit was restarted. Its database, saved offset, parser, buffer, and output were preserved.

No history replay or state reset was used. Safe backfill depended on four facts:

1. The current file was the same file the forwarder had been reading.
2. The saved offset was exactly on a line boundary.
3. The previous line was Graylog's newest document.
4. Alert identifiers in the missed window were unique.

## Verification

- The bounded missed window arrived without duplicate alert identifiers.
- The benign high-level alert and its control each appeared once.
- The high-level alert generated a downstream event and case.
- A naturally occurring alert then showed no timestamp lag and no unread bytes at the check.
- No new forwarder errors appeared after the restart.

## Caveat

Live forwarding and bounded backfill were proven. Prevention through a later manager restart or rotation was not deliberately tested. Monitoring should catch recurrence; it does not prove recurrence is impossible.
