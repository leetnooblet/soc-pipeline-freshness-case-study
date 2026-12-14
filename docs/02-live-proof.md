# Benign live synthetic proof

Offline coverage does not prove collection, decoding, rule precedence, forwarding, indexing, or case creation. A small live proof therefore used only inert markers on an authorized lab Windows endpoint.

## Cases

- An inert text file whose name contained a synthetic probe marker.
- An ordinary inert text-file control.
- A local echo command containing a synthetic process marker.
- An ordinary local echo control.

There was no attack framework, exploit, webshell, network traffic to an indicator, credential, account creation, persistence, evasion, or configuration change. Each case ran once, and only the dedicated test files were removed afterward.

## Stage-by-stage result

| Case | Endpoint telemetry | Wazuh | Downstream |
|---|---|---|---|
| Marker text file | No Sysmon file-creation event | No alert | Not applicable |
| Ordinary text file | No file-creation event | No file alert | Not applicable |
| Marker echo | Sysmon process event | High-level upstream community rule fired | Initially missing |
| Ordinary echo | Sysmon process event | Low-level general process rule only | Control behaved as expected |

Two different misses mattered:

1. **Collection miss.** The endpoint Sysmon configuration did not include that text-file shape in that location. This neither proves nor disproves the downstream file rule.
2. **Forwarding miss.** The high-level process alert existed in Wazuh but did not appear in Graylog. Graylog was healthy; the forwarder service was active while repeatedly logging a tail error.

The case-management layer was not claimed until downstream evidence existed. That restraint turned a detection demo into a pipeline incident investigation.

## Lesson

Test each stage separately:

`collection -> agent -> decoder/rule -> alert file -> forwarder -> index -> event definition -> case`

A green service check at any one stage says little about the chain.
