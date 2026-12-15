# Start here: Is the security camera really recording?

A plain-language guide to this project. You do not need to be a security
expert to read it. The hands-on part near the end is for IT staff.

## What this is, in plain words

This is the true story of a small lab security setup, plus one small
checking tool you can learn from. A harmless test showed that security
alerts were being created, but they had quietly stopped arriving where
people would see them. Everything looked "on." The alerts just were not
getting through.

Think of a security camera. The power light is on. The camera looks fine.
But nobody checked whether new video was actually being saved. This
project is about checking the recording, not just the power light.

## Why it was made

Attack tools in the news can move fast, and small teams cannot buy
everything. So the work here asked a safer, cheaper question:

> Without running any attack tool, what would our own logs and alerts
> actually catch — and would we even see the alert?

Answering that question found two useful things. First, some honest gaps
in what the logs covered. Second, and more important, a quiet break in
the path alerts travel. A detection you never see does not protect
anyone.

No attack framework was downloaded or run for this work. The tests used
invented log lines and harmless markers in an authorized lab.

## Who this is for — and who should stop here

Good for:

- Ambassadors and leaders who want the lesson in plain language.
- Small IT teams and other PSUs that collect security logs and want to
  prove alerts still arrive.
- Anyone who has ever trusted a green "running" light.

Please stop and hand this to your IT or security staff if:

- You do not run the log system yourself.
- You would be touching a live, production system.
- You are not sure you have permission to test.

Reading the story is safe for everyone. Changing a live log pipeline is
IT work, with a backup and a plan.

## The story in five short steps

1. **Invented tests first.** Made-up log lines, based on public defensive
   reporting, were checked offline. See
   [the behavior demo](docs/01-behavior-demo.md).
2. **One harmless live test.** A safe marker in a lab made a real alert.
   The alert existed at the start of the path, but not at the end. See
   [the benign live proof](docs/02-live-proof.md).
3. **The quiet break.** The program that carries alerts along still
   showed as running, but it was stuck on an old entry for the alert
   file. See [the forwarding incident](docs/04-forwarding-incident.md).
4. **A regular freshness check.** A read-only check now compares the
   newest alert at the start with the newest alert at the end. See
   [the freshness check](docs/05-freshness-check.md).
5. **The same care, again.** Public fingerprints of another attack tool
   were studied without running that tool. Only a narrow, harmless part
   was live-proven. The rest is plainly listed as unproven. See
   [the CyberStrike chapter](docs/06-cyberstrike-fingerprints.md).

There is also a [gap-closing plan](docs/03-ai-soc-gap-plan.md). Its short
version: prove your alerts arrive before you buy or build anything
fancy on top of them.

## What you need

To just read and learn: nothing but this folder.

To run the included tests: a computer with Python 3. No extra packages.

To try the example freshness check for real, IT staff need:

- A lab setup like the one in the story: Wazuh making alerts, Fluent Bit
  carrying them, and a Graylog-style search index receiving them.
- Python 3 and the common `curl` tool on the Linux computer that can
  read the alert file.
- Permission to read the alert file, the carrier's progress file, and
  the search index. Read-only is enough.
- Your own settings, kept outside this folder. Never put passwords,
  keys, or certificates in a shared repository.

If your log tools are different, you can still copy the idea: compare
the newest item at the start, the newest item at the end, and how much
is waiting unread.

## Step-by-step directions

### Part A — Safe for anyone: run the included tests

These tests use only invented material in this folder. They touch no
live system.

1. Open a terminal in this project's folder.
2. Run:

   ```bash
   python3 -m unittest discover -s tests -v
   ```

3. You should see each test end in `ok`, and `OK` at the end.

That only proves the example code and invented fixtures behave as
expected on your computer. It proves nothing about your live logs.

Please do not send the invented log lines in `examples/` into a real
system to "simulate an attack." That needs explicit permission and a
written test plan. See [the examples note](examples/README.md).

### Part B — For IT staff: try the freshness check in a lab

The example script is `examples/freshness_check.py`. One run does one
check and prints the result. It never repairs, restarts, resets, or
replays anything. Scheduling it, and deciding who gets told, are
separate choices for your team.

1. **Start in a lab, not production.** Read
   [the freshness check chapter](docs/05-freshness-check.md) and
   [limitations and safe use](SECURITY.md) first.
2. **Gather your settings.** Three are required:
   - `FLUENT_BIT_DB_PATH` — the carrier's progress file (its tail
     database). This is its bookmark in the alert file.
   - `SEARCH_BASE_URL` — the address of your search index's API.
   - `SEARCH_INDEX_PATTERN` — which index holds the alerts.

   Optional settings include `WAZUH_ALERTS_PATH` (the alert file, if
   yours is not in the standard place), `SEARCH_TIMESTAMP_FIELD`,
   `MAX_LAG_SECONDS` (how far behind is "too far"; the default is five
   minutes), and certificate and key paths if your search index needs
   them.
3. **Set the settings and run one check.** Replace every placeholder
   with your own lab values:

   ```bash
   WAZUH_ALERTS_PATH="/path/to/alerts.json" \
   FLUENT_BIT_DB_PATH="/path/to/fluent-bit-tail.db" \
   SEARCH_BASE_URL="<your-search-api-address>" \
   SEARCH_INDEX_PATTERN="<your-index-pattern>" \
   python3 examples/freshness_check.py
   ```

4. **Read the result** (explained below). If the first look seems stale,
   the script waits briefly and checks once more, so a momentary delay
   does not cause a false alarm.
5. **Only then decide about a schedule.** A check that runs once an hour
   can still leave you blind for about an hour. Pick how often to run it
   based on how long you can stand not knowing. Keep it read-only, keep
   it quiet when things are fresh, and have a person own any repair.

## What the output means

The script prints a short report. The lines that matter most:

- `"status": "fresh"` — the newest alert at the end is close enough to
  the newest alert at the start. The recording is saving.
- `"status": "stale"` — alerts at the end are too far behind, or the
  index is empty. Something on the path needs a person to look.
- `"status": "check_failed"` — the check itself could not run, for
  example a missing setting. That is not proof the pipeline is broken.
  Fix the check first.
- `lag_seconds` — how far behind the end is, in seconds.
- `unread_bytes` — how much of the alert file the carrier has not read
  yet. A growing number is a warning sign.
- `in_tail_errors_last_70m` — recent carrier errors, when the computer
  allows reading them. Report this separately. Data can be fresh while
  errors are piling up, and that still matters.

For scripts and schedules, the exit code says the same thing: `0` means
fresh, `1` means stale, and `2` means the check could not run.

Before sharing output in a ticket or chat, read it first. Times and
system details can reveal more than you mean to share.

## What to do next — and when to stop

- **Fresh:** note it and move on. Keep checking on a schedule.
- **Stale:** call your IT or security staff. Do not restart services,
  reset bookmarks, or replay old alerts on your own. Those steps can
  create duplicates or lose evidence. Back up settings and state first,
  and let a person who knows the system decide.
- **Check failed:** fix the check's settings or permissions. A broken
  checker is its own problem.
- **Fresh data but recurring errors:** say both things plainly. "Healthy"
  would hide the errors. "Broken" would ignore the arriving data.

Never restart a production system just to see whether this failure
happens to you.

## Honest limits

- This is a case study and one example check. It is **not a full security
  operations center**, not a detection pack, and not a promise that you
  will catch an attack.
- The live proofs were **narrow**: harmless markers, in one lab, for a
  few specific shapes. Other shapes, other log formats, and real attack
  behavior remain unproven.
- The freshness check is **read-only**. It can tell you alerts stopped
  arriving. It cannot tell you the rules are right, the clocks agree,
  every computer is reporting, or anyone reviewed the case.
- The repair worked, but **prevention is unproven**. The error noise may
  return after a future restart, even if data stays fresh. That is why
  the check keeps watching.
- Do not run attack frameworks to copy this work. You do not need to.
  Public defensive reporting, invented fixtures, and harmless markers
  answered the useful questions here.
- Private detection files are not in this repository, and thresholds
  from one lab do not fit another. Learn your own normal first.

Use is covered by the limited-use [LICENSE](LICENSE): personal,
educational, and internal defensive use is permitted.

## Tiny glossary

- **SOC** — security operations center. The people and tools that watch
  for trouble.
- **Alert** — a message that says "this looks worth a look."
- **Log** — a running diary a computer keeps about what happened.
- **Forwarder** — the carrier program that moves alerts from where they
  are made to where people search them.
- **Index** — the searchable filing cabinet at the end of the path.
- **Offset** — the carrier's bookmark: how far it has read.
- **Freshness** — how close the end of the path is to the start.
- **Fixture** — invented test material. Not real traffic, not a real
  attack.
- **Baseline** — learning what normal looks like before calling
  something abnormal.
- **Read-only** — looks, but does not change anything.
