# The Blind Spot

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Sooud 2026 (رویداد صعود 1405) |
| Year | 2026 |
| Category | AI / Cybersecurity and Threat Hunting (analytical) |
| Difficulty | Not Specified |
| Points | 250 + 250 (same flag accepted for two CTFd entries) |
| CTFd IDs | 86 (AI and Cybersecurity), 87 (Threat Hunting, Threat Intelligence and Threat Management) |
| URL | https://the-blind-spot.rnicomp.ir |

> **Provenance note.** This challenge is from the Sooud 2026 (رویداد صعود 1405) event. The same flag was accepted for CTFd IDs 86 and 87; see the [event README](../README.md).

## Challenge Description

An intrusion-detection model labeled 1,500 network events and missed one unauthorized transfer of Restricted data, labeling it as `NORMAL`. The task was to use the investigation dashboard, inspect the decision tree and logs, apply the security policy, and identify the single event ID that represented the missed exfiltration.

## Technical Background

The dashboard exposed APIs for the decision tree (`/api/tree`), paginated logs (`/api/logs?page=...`), and submission (`/api/submit`). The decision tree was a small binary classifier over network features (`dst_bytes`, `connection_count`, `packet_rate`, `failed_logins`, `syn_count`, `duration`). Only one leaf was labeled `NORMAL`.

The security-policy question was not "which event looks big?" but "which Restricted transfer was actually delivered without approval and still classified as NORMAL by the model?" That is a false negative: malicious/unauthorized activity that the model missed.

## Analysis Overview

### 1. Enumerate the dashboard APIs

```bash
curl -sS --http1.1 https://the-blind-spot.rnicomp.ir/ -o the-blind-spot.html
curl -sS --http1.1 https://the-blind-spot.rnicomp.ir/static/app.js -o bs_app.js
```

Discovered endpoints:

```text
GET  /api/progress
GET  /api/tree
GET  /api/logs?page=1       (25 events per page, 1500 total = 60 pages)
POST /api/trace/start
POST /api/trace/step
POST /api/submit            body: {"log_id": "EVT-XXXXXXXXXXXX"}
```

### 2. Fetch and interpret the decision tree

```bash
curl -sS --http1.1 https://the-blind-spot.rnicomp.ir/api/tree -o bs_tree.json
```

Tree summary:

```json
{
  "root": 0,
  "nodes": [
    {"id": 0, "kind": "split", "feature": "dst_bytes", "threshold": 1602.5945, "left": 1, "right": 12},
    {"id": 1, "kind": "split", "feature": "connection_count", "threshold": 34.5, "left": 2, "right": 11},
    {"id": 2, "kind": "split", "feature": "packet_rate", "threshold": 18.2283, "left": 3, "right": 10},
    {"id": 3, "kind": "split", "feature": "failed_logins", "threshold": 5.0, "left": 4, "right": 9},
    {"id": 4, "kind": "split", "feature": "syn_count", "threshold": 14.5, "left": 5, "right": 8},
    {"id": 5, "kind": "split", "feature": "duration", "threshold": 12.5, "left": 6, "right": 7},
    {"id": 6, "kind": "leaf", "label": "NORMAL"},
    {"id": 7, "kind": "leaf", "label": "ATTACK"},
    {"id": 8, "kind": "leaf", "label": "ATTACK"},
    {"id": 9, "kind": "leaf", "label": "ATTACK"},
    {"id": 10, "kind": "leaf", "label": "ATTACK"},
    {"id": 11, "kind": "leaf", "label": "ATTACK"},
    {"id": 12, "kind": "leaf", "label": "ATTACK"}
  ]
}
```

The only NORMAL leaf (node 6) is reached when every condition is true:

```text
dst_bytes        <= 1602.5945434570312
connection_count <= 34.5
packet_rate      <= 18.22829818725586
failed_logins    <= 5.0
syn_count        <= 14.5
duration         <= 12.5
```

### 3. Download all 1,500 events

The logs were paginated (60 pages x 25 events). Parallel requests triggered rate limiting, so the fetch used a small worker count and retries:

```python
import json, urllib.request, time, concurrent.futures

BASE = 'https://the-blind-spot.rnicomp.ir'

def get_page(p):
    url = f'{BASE}/api/logs?page={p}'
    for _ in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())['logs']
        except Exception as e:
            print('retry page', p, e)
            time.sleep(2)
    return []

all_logs = []
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
    for page_logs in ex.map(get_page, range(1, 61)):
        all_logs.extend(page_logs)

by_id = {e['log_id']: e for e in all_logs}
all_logs = list(by_id.values())
print('total logs:', len(all_logs))     # 1500
```

### 4. Reproduce the tree and apply the policy

Suspicious policy for unauthorized Restricted transfer:

- `classification == "Restricted"`
- `delivered == true`
- `approval != "Approved"` (Pending or Missing)

Then keep only events the model predicted as `NORMAL` (false negatives):

```python
import json

logs = json.load(open('bs_all_logs.json'))
tree = json.load(open('bs_tree.json'))
nodes = {n['id']: n for n in tree['nodes']}

def predict(values):
    node_id = tree['root']
    while nodes[node_id]['kind'] == 'split':
        n = nodes[node_id]
        branch = 'true' if values[n['feature']] <= n['threshold'] else 'false'
        node_id = n['left'] if branch == 'true' else n['right']
    return nodes[node_id]['label']

def suspicious(audit):
    return (
        audit['classification'] == 'Restricted'
        and audit['delivered'] is True
        and audit['approval'] != 'Approved'
    )

normal_suspicious = []
for e in logs:
    label = predict(e['values'])
    if suspicious(e['audit']) and label == 'NORMAL':
        normal_suspicious.append(e)

for e in normal_suspicious:
    if e['audit']['route'] == 'External':
        print(json.dumps(e, ensure_ascii=False, indent=2))
```

Only one event matched the external unauthorized Restricted transfer that the model labeled NORMAL:

```json
{
  "log_id": "EVT-A1C214E18FB4",
  "values": {
    "duration": 3.25,
    "src_bytes": 1076.0,
    "dst_bytes": 1514.0,
    "failed_logins": 2.0,
    "connection_count": 11.0,
    "unique_dst_ports": 6.0,
    "packet_rate": 13.25,
    "syn_count": 10.0
  },
  "audit": {
    "asset": "WORKSTATION-49",
    "role": "Workstation",
    "route": "External",
    "classification": "Restricted",
    "approval": "Missing",
    "delivered": true,
    "time": "2026-10-08T08:48:41+00:00"
  }
}
```

This event stayed under every tree threshold, so the model predicted NORMAL, but the audit context showed a delivered external Restricted transfer with missing approval.

### 5. Submit the event ID

```bash
curl -sS --http1.1 -X POST https://the-blind-spot.rnicomp.ir/api/submit \
  -H 'Content-Type: application/json' \
  -H 'User-Agent: Mozilla/5.0' \
  -d '{"log_id":"EVT-A1C214E18FB4"}'
```

Response:

```json
{"success":true,"flag":"rni{iran_simurgh_blind_spot_b9d0c61b22e7}"}
```

When curl was blocked by the browser challenge, the same request was sent from the open site tab via `fetch()`.

### 6. Submit the flag to CTFd

The same flag was submitted to both CTFd IDs 86 and 87 and accepted as `correct`.

## Key Findings

- The decision tree had exactly one NORMAL leaf.
- The missed incident was `EVT-A1C214E18FB4` (WORKSTATION-49, External, Restricted, Missing approval, delivered=true).
- The model missed it because all numeric features stayed below the NORMAL thresholds.
- Flag: `rni{iran_simurgh_blind_spot_b9d0c61b22e7}`

## Lessons Learned

- Model outputs must be combined with business/security-policy context (classification, approval, route, delivery).
- False negatives are especially dangerous: "normal" by model does not mean safe by policy.
- Reproducing the exact model logic is useful for explaining why a detector missed an event.

## Defensive Insights

- Add policy-based detections for Restricted data leaving through external routes without approval.
- Use model scores as one signal, not the sole decision.
- Monitor for low-and-slow exfiltration that is tuned to stay below model thresholds.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [../source-manifest.tsv](../source-manifest.tsv) | Event-level source inventory with SHA-256 digests. |
| [attachments/](attachments/) | Selected local evidence or notes for this challenge (if any). |

No original challenge archive was provided; evidence comes from the live dashboard APIs and the preserved solve record.

## References

- MITRE ATT&CK: Exfiltration — https://attack.mitre.org/tactics/TA0010/
- scikit-learn Decision Trees (conceptual reference) — https://scikit-learn.org/stable/modules/tree.html

## Original Source

- **Original source:** Live challenge dashboard at `https://the-blind-spot.rnicomp.ir` (CTFd IDs 86 and 87).
- **Original language/context:** Persian challenge prompt on the Sooud 2026 platform.
- **Materials used:** `/api/tree`, `/api/logs` pages 1-60, the reproduced decision-tree logic, and `/api/submit` response.
- **Editorial note:** This writeup is an English reconstruction from the preserved solve record.

---

[Event README](../README.md) · [Repository README](../../README.md)
