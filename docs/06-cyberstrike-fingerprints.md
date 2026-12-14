# CyberStrike fingerprints without running CyberStrike

A follow-up evaluation in December 2026 asked whether
`CyberStrikeus/CyberStrike` was worth testing. It is not CyberStrikeAI,
an unrelated tool with a similar name. Public project material describes
CyberStrike as an autonomous offensive-security harness for reconnaissance,
vulnerability discovery, exploitation, and reporting. Independent static
analysis also described post-exploitation modules, an unauthenticated
callback management interface, and model-provider client impersonation
concerns.

The defensive answer was to mine public fingerprints, not to run the tool.
Nothing was cloned, downloaded, installed, executed, or contacted. Running
an autonomous offensive framework was unnecessary to answer the narrower
question: which documented defaults could existing telemetry recognize?

## Evidence and its limits

The main source was independent, read-only static analysis of public code
and history at commit `32192b6`, not observed runtime behavior and not an
attribution claim. Defaults can be renamed, upstream code can change, and
much agent traffic is model-written or produced by standard tools. Absence
of a fingerprint therefore proves very little.

Public-code defaults worth defensive attention included:

- a self-naming Windows scheduled-task name, `CyberStrikeUpdate`
- a self-naming WMI namespace, `root\cs_persist`
- Docker and Kubernetes labels naming CyberStrike
- an exact `cyberstrike` web user agent in a documented retry path
- a truncated browser user agent also seen in unrelated tools
- a callback management service on public TCP port 8053 by default

The first four are comparatively specific when they appear on hosts that
should not run penetration-testing tooling. They can still occur in
authorized testing, training, research, cleanup verification, or replayed
test data. The truncated user agent and the port are low-specificity
context: neither should page anyone by itself, and an unknown service
should never be probed merely to confirm a hunt.

Vendor statements about confirmation gates, budgets, and rate limits were
treated as claims. No wire signature was derived from them without a
defensible public pattern.

## Small detection pack

Existing community and local detection material was checked first. Rules
naming CyberStrikeAI were not coverage for this different tool, and the
exact CyberStrike defaults above were a genuine gap.

A small detection-only pack covered the specific fingerprints where a
plausible Wazuh telemetry shape existed, kept the truncated user agent at
context level, and left other ideas as hunts. Hunt topics included Windows
task-creation and WMI events, container-platform audit records, web
application firewall logs, the callback port correlated with asset and
process context, and generic agentic web-traffic patterns after local
baselining.

Offline validation used invented events only. Intended shapes matched, and
near misses stayed quiet, including the similarly named unrelated tool and
a complete ordinary browser user agent. That validates the modeled logic,
not live decoders, rule precedence, collection, or alert routing.

Private rule files, identifiers, and fixtures are not included in this
repository.

## Loaded first

The detection-only rules were later loaded on a lab Wazuh manager after a
backup, a collision check, and a successful Wazuh configuration test. The
manager was restarted, expected daemons returned, natural ingestion
resumed, and no matching alerts were present at that check.

At that point the status was deliberately **loaded, not live-proven**.
Offline fixtures had not established real decoder fields, rule precedence,
endpoint collection, forwarding, or downstream case routing. A later
approved benign proof narrowed that uncertainty; it did not remove it for
the whole pack.

Collection gaps matter as much as strings:

- Command-line rules miss API-only creation.
- Container labels usually belong in audit or API logs, not command lines.
- Apache/Nginx-shaped web rules do not solve IIS W3C decoding.
- Burst patterns need correlation and application baselines, not a copied
  threshold.

## Fresh data, recurring errors

The manager restart also tested the lesson from the earlier forwarding
incident, though not cleanly.

On post-restart checks, Wazuh and Graylog held the same newest natural
alert, with no timestamp lag and no unread bytes at those moments. Data
flow and forwarder offset advancement were therefore proven for those
checks. At the same time, the Fluent Bit tail resumed logging recurring
“no such file or directory” errors.

Diagnosis found a narrower version of the earlier failure. The forwarder
still held a deleted pre-restart hardlink directory entry for the same live
alert file. Under stat polling it kept reading that file, so indexed data
stayed fresh, while its tail state kept reporting the missing old entry.
That differs from the earlier inotify failure, where forwarding stopped.

Configuration and forwarder state were backed up first. The smallest
evidence-based repair was to restart only the forwarder, with no
configuration change, state reset, or history replay. It reopened the live
alert path with offset continuity. A checked window showed no duplicate
alert identifiers, forwarding stayed fresh with no unread bytes, and no
further tail errors appeared through the short observation and benign
proof that followed.

Those facts still must be reported separately:

- **Freshness:** current in the checks performed.
- **Error state:** cleared for that short observation, not proven durable.
- **Recurrence prevention:** not proven through the next manager restart or
  rotation. Based on the mechanism, the error noise may return after a
  future manager restart even if stat polling keeps data fresh.

Calling the pipeline simply “healthy” would hide that limit. Calling it
“broken” would contradict the indexed data. A useful freshness check
should preserve both states, alert on stale data, and make recurring
forwarder errors visible without auto-repairing or restarting anything.

## A narrow benign live proof

Only after forwarding was fresh did a benign proof run on a lab Windows
host. It used inert local echo markers carrying the two public Windows
fingerprint strings, plus an ordinary control. No CyberStrike code was
downloaded, cloned, executed, or contacted. No scheduled task or WMI
object was created, and there was no persistence, network traffic to an
indicator, credential, account, or endpoint configuration change.

Both Windows Sysmon process-creation fingerprint rules fired at high
severity and reached Wazuh, Graylog, and downstream case collection. The
ordinary control did not fire either fingerprint rule. For those inert
shapes, that proves endpoint process collection, decoder fields, rule
precedence, forwarding, indexing, and downstream case collection.

It does not prove the rest of the pack. Linux and container shapes, the
exact web user agent, the truncated-user-agent context signal, IIS W3C,
API-only task or WMI creation, container and firewall feeds, current
upstream defaults, real CyberStrike behavior, and AI investigation remain
unproven. A baseline period should still precede paging, and the
low-specificity user-agent signal should remain context only and never
page by itself.

## Public sources

- CyberStrike project, checked December 2026:
  <https://github.com/CyberStrikeus/CyberStrike>
- “Beyond ARTEX: what 14 AI pentest tools give away,” published
  November 13, 2026; tools analyzed as of November 11, 2026:
  <https://andpalmier.com/posts/agentic-frameworks-beyond-artex/>

No attack commands, payloads, exploit steps, or persistence instructions
are reproduced here.
