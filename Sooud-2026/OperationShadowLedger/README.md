# Operation Shadow Ledger

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Sooud 2026 (رویداد صعود 1405) |
| Year | 2026 |
| Category | DFIR / Threat Intelligence (analytical) |
| Difficulty | Not Specified |
| Points | 300 |
| CTFd ID | 82 |
| URL | https://operation-shadow-ledger.rnicomp.ir/ |

> **Provenance note.** This challenge is from the Sooud 2026 (رویداد صعود 1405) event. The preserved solve record and the original log archive are published in this challenge directory; see the [event README](../README.md).

## Challenge Description

Caspian Logistics (لجستیک کاسپین) discovered that shipping ledgers no longer matched the expected records. The investigation required following the trail across web, authentication, and proxy logs, isolating a forged artifact hash, matching it against an offline threat-intelligence (CTI) feed, and reporting the real threat actor name to the gatekeeper portal.

## Technical Background

The provided archive (`caspian_logs.tar.gz`) contained four files:

- `auth.log` — SSH/authentication events
- `web_access.log` — web/API access events
- `proxy.log` — outbound proxy events with artifact hashes
- `cti_feed.json` — offline CTI indicators with threat actor names and campaigns

The solution correlates the same SHA-256 artifact hash across logs, maps the attack phases (initial access, execution, command and control), and matches the hash to the CTI entry.

## Analysis Overview

### 1. Extract the logs

```bash
mkdir -p caspian && cd caspian
tar -xzf /home/solcoteh/Downloads/caspian_logs.tar.gz
find . -type f -printf '%p %s\n'
```

Files:

```text
./caspian_logs/cti_feed.json 2294
./caspian_logs/proxy.log 19791
./caspian_logs/auth.log 13363
./caspian_logs/web_access.log 16244
```

### 2. Find SHA-256 hashes across the logs

```bash
grep -RnoE '[a-f0-9]{64}' .
```

Output:

```text
./cti_feed.json: ... five indicator hashes
./auth.log:53:8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d
./proxy.log:52:8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d
./proxy.log:59:8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d
./proxy.log:65:8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d
./proxy.log:69:8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d
```

### 3. Reconstruct the suspicious activity

Proxy (non-routine lines):

```bash
grep -v 'note=routine' proxy.log
```

Key lines:

```text
2026-10-14T08:43:12Z action=ALLOW src=192.0.2.10 user=ops.ledger dst_host=sync-node.caspian-cdn.example dst_ip=198.51.100.77 dst_port=443 method=POST bytes=512 artifact_sha256=8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d phase=command_and_control
2026-10-14T08:48:12Z ... same artifact/hash ... phase=command_and_control
2026-10-14T08:53:12Z ... same artifact/hash ... phase=command_and_control
2026-10-14T08:58:12Z ... same artifact/hash ... phase=command_and_control
```

Authentication anomalies:

```bash
grep -vE 'Accepted password|Session closed' auth.log
```

Key lines:

```text
Oct 14 08:35:00 ... Failed password for ops.ledger from 203.0.113.42 port 51000
Oct 14 08:35:12 ... Failed password for ops.ledger from 203.0.113.42 port 51001
Oct 14 08:35:24 ... Failed password for ops.ledger from 203.0.113.42 port 51002
Oct 14 08:35:36 ... Failed password for ops.ledger from 203.0.113.42 port 51003
Oct 14 08:36:12 ... Accepted password for ops.ledger from 203.0.113.42 port 51010 phase=initial_access
Oct 14 08:40:27 ... audit-stub[8810]: Process notice user=ops.ledger artifact=ledger_sync_helper.bin sha256=8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d phase=execution
```

Web anomalies:

```bash
awk '$9 !~ /^(200|204|304)$/ {print}' web_access.log
```

Key lines:

```text
203.0.113.42 - - [14/Oct/2026:08:35:00 +0000] "POST /auth/login HTTP/1.1" 401 312 ...
...
203.0.113.42 - ops.ledger [14/Oct/2026:08:40:12 +0000] "POST /api/v1/admin/import?file=ledger_sync_helper.bin HTTP/1.1" 201 128 "-" "curl/8.5.0"
```

Attack chain:

1. Brute force against `ops.ledger` from `203.0.113.42` -> `initial_access`
2. Upload of `ledger_sync_helper.bin` to `/api/v1/admin/import`
3. Execution of artifact hash `8e50165...` -> `execution`
4. Repeated C2 POSTs to `sync-node.caspian-cdn.example` with the same hash -> `command_and_control`

### 4. Match the hash in the CTI feed

```bash
python3 - <<'PY'
import json, re
logs = open('caspian_logs/auth.log').read() + open('caspian_logs/proxy.log').read()
hashes = set(re.findall(r'\b[a-f0-9]{64}\b', logs))
feed = json.load(open('caspian_logs/cti_feed.json'))
for entry in feed['entries']:
    if entry['indicator_sha256'] in hashes:
        print(entry['threat_actor'], entry['aliases'], entry['campaign'])
PY
```

Output:

```text
SHADOW-SIMURGH ['SIMURGH-DRIFT'] Shadow Ledger
```

The matching CTI entry (CTI-2026-0103) contained:

```json
{
  "id": "CTI-2026-0103",
  "indicator_sha256": "8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d",
  "threat_actor": "SHADOW-SIMURGH",
  "aliases": ["SIMURGH-DRIFT"],
  "campaign": "Shadow Ledger",
  "tactics": ["Initial Access", "Execution", "Command and Control"],
  "confidence": "high"
}
```

### 5. Submit hash and actor to the portal

The portal was behind an ArvanCloud browser challenge, so the verification request was sent from a real browser tab context:

```js
const r = await fetch('/verify', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    artifact_hash: '8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d',
    threat_actor: 'SHADOW-SIMURGH'
  })
});
console.log(await r.text());
```

Response:

```json
{
  "verified": true,
  "message": "Attribution confirmed.",
  "flag": "rni{simurgh_c4spian_l3dg3r}"
}
```

The flag was then submitted to CTFd (`challenge_id: 82`) and accepted as `correct` (300 points).

## Key Findings

- Forged/malicious artifact hash: `8e50165aa5ce0442e9ea7a6bb4a16c15127b4e985200857ba2f520bee6dc1f0d`
- Artifact name: `ledger_sync_helper.bin`
- Compromised account: `ops.ledger` (source IP `203.0.113.42`)
- C2 destination: `sync-node.caspian-cdn.example` (`198.51.100.77:443`)
- CTI match: `SHADOW-SIMURGH` (alias `SIMURGH-DRIFT`, campaign `Shadow Ledger`)
- Flag: `rni{simurgh_c4spian_l3dg3r}`

## Lessons Learned

- Correlate the same indicator (hash/IP/user/artifact) across multiple log sources before attributing.
- Non-routine log lines and abnormal HTTP statuses are good starting points.
- CTI matching should use the full indicator and the canonical threat actor name.

## Defensive Insights

- Alert on brute-force login patterns followed by a successful login.
- Monitor admin import endpoints for unexpected artifact uploads.
- Egress-filter/proxy-alert on unknown destinations and repeated beacon-like POSTs.
- Use hash-based IOC matching in SIEM/EDR pipelines with vetted CTI feeds.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [source/original/caspian_logs.tar.gz](source/original/caspian_logs.tar.gz) | Original delivered log archive (preserved byte-for-byte). |
| [source/extracted/](source/extracted/) | Complete outer extraction of the archive (`auth.log`, `proxy.log`, `web_access.log`, `cti_feed.json`). |
| [../source-manifest.tsv](../source-manifest.tsv) | Event-level source inventory with sizes and SHA-256 digests. |

## References

- MITRE ATT&CK: Brute Force (T1110) — https://attack.mitre.org/techniques/T1110/
- MITRE ATT&CK: Command and Control — https://attack.mitre.org/tactics/TA0011/

## Original Source

- **Original package:** `caspian_logs.tar.gz` (delivered with the challenge).
- **Original language/context:** Persian challenge prompt; logs/CTI data in English/structured text.
- **Materials used:** `auth.log`, `web_access.log`, `proxy.log`, `cti_feed.json`, and the `/verify` portal response.
- **Editorial note:** This writeup is an English reconstruction from the preserved solve record. The original archive and extracted logs are published unchanged under `source/`.

---

[Event README](../README.md) · [Repository README](../../README.md)
