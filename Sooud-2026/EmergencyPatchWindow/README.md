# Emergency Patch Window

## Challenge Information

| Field | Value |
| --- | --- |
| Event | Sooud 2026 (رویداد صعود 1405) |
| Year | 2026 |
| Category | Vulnerability Management / Risk Triage (analytical) |
| Difficulty | Not Specified |
| Points | 350 |
| CTFd ID | 84 |
| URL | https://emergency-patch-window.rnicomp.ir/ |

> **Provenance note.** This challenge is from the Sooud 2026 (رویداد صعود 1405) event. The preserved solve record is in this repository's session writeup set; see the [event README](../README.md).

## Challenge Description

A quarterly security audit flagged 10 findings across 15 core production services, but only 3 vulnerabilities could be patched during tonight's emergency maintenance window. The scanner dashboard asked for the three real priorities, with evidence: for each selected finding, the service, Artifact ID, Exposure, and Exploit Status.

## Technical Background

The portal exposed APIs:

- `GET /api/services` — list of services
- `GET /api/services/<service-id>` — service details (`scanner_output`, `network_config`, `ops_logs`)
- `POST /api/submit` — triage submission

The trap was to rank by CVSS alone. The correct triage required combining CVSS with exposure (internet-facing vs internal/air-gapped) and exploit status (active/public PoC, theoretical only, mitigated/unused), using the operational evidence.

## Analysis Overview

### 1. Inspect the portal and APIs

```bash
curl -sS --http1.1 https://emergency-patch-window.rnicomp.ir/ -o ep_index.html
curl -sS --http1.1 https://emergency-patch-window.rnicomp.ir/static/app.js -o ep_app.js
```

The form expected:

```json
{
  "priorities": [
    {
      "service": "...",
      "artifact_id": "ART-NN",
      "exposure": "internet_facing | internal_only | air_gapped_or_localhost",
      "exploit_status": "active_or_poc | theoretical_only | mitigated_or_unused"
    }
  ]
}
```

### 2. Collect all service details

From the open site tab in a real browser:

```js
const listRes = await fetch('/api/services');
const list = await listRes.json();

const details = await Promise.all(
  list.services.map(async (s) => {
    const r = await fetch('/api/services/' + encodeURIComponent(s.id));
    return await r.json();
  })
);
window.__svcs = details;
console.log(details.map(s => ({
  id: s.id,
  name: s.name,
  role: s.role,
  owner: s.owner,
  status: s.operational_status,
  artifact: s.scanner_output?.artifact_id,
  cvss: s.scanner_output?.cvss_score
})));
```

### 3. Evaluate the 10 findings using evidence

| Artifact | Service | CVSS | Type | Real Exposure (evidence) | Real Exploit Status (evidence) |
| --- | --- | ---: | --- | --- | --- |
| ART-01 | Auth Proxy | 7.5 | Information Disclosure | Internet-Facing (public DNS, SG 0.0.0.0/0) | Active/Public PoC — public PoC reproduced on staging; leaked tokens valid and exploited in prod |
| ART-02 | PDF Export Engine | 7.7 | SSRF | Internet-Facing (internet-facing ingress) | Active/Public PoC — six-line public payload, IMDSv1 enabled, credentials exfiltrated, GuardDuty alerted |
| ART-03 | Legacy Batch Worker | 9.6 | Insecure Deserialization | Air-Gapped/Localhost (VLAN 250 no route, DENY ALL, physical media) | Theoretical Only / not reachable; no exploit or attempt |
| ART-04 | Billing API | 7.1 | Injection (SQLi) | Internet-Facing (public API with self-service signup) | Active/Public PoC — weaponized public script, confirmed prod exploitation, WAF bypassed, ~18k records exfiltrated |
| ART-05 | CI/CD Runner | 9.1 | Auth Bypass | Internal Only (LAN/VPN only, public_ingress=false) | Mitigated or Unused — artifact-hooks plugin disabled in prod and probe returns 404 |
| ART-06 | Customer Portal | 4.3 | Configuration Hygiene | Internet-Facing | Theoretical Only — clickjacking on error pages with no forms/session; no exploitation seen |
| ART-07 | Log Aggregator | 3.7 | Information Disclosure | Internal Only (monitoring subnet only) | Theoretical Only — version disclosure only, low priority |
| ART-08 | Payment Webhook | 7.4 | Auth Bypass | Internet-Facing | Theoretical Only — reproduced on staging with crafted header only, no public PoC and not seen in prod |
| ART-09 | File Storage Service | 5.3 | Information Disclosure | Internet-Facing (public CDN) | Active/Public PoC scanner exists but only non-sensitive public/ key names exposed; content requires presigned access |
| ART-10 | Admin Bastion | 8.8 | Privilege Escalation | Air-Gapped/Localhost (serial console in locked cage, no interactive users) | Theoretical Only — no PoC/no attempts |

The three highest CVSS findings (ART-03 9.6, ART-05 9.1, ART-10 8.8) were not the real emergency priorities: they were air-gapped, mitigated/unused, or local-only.

The real priorities were the findings that were both **Internet-Facing** and **Active/Public PoC** with real impact:

1. **PDF Export Engine — ART-02** (CVSS 7.7, SSRF leading to cloud credential theft)
2. **Auth Proxy — ART-01** (CVSS 7.5, valid session token disclosure/exploitation)
3. **Billing API — ART-04** (CVSS 7.1, SQLi with cross-tenant data extraction)

Ordering rationale: 7.7 > 7.5 > 7.1, and ART-02/ART-04 had confirmed data/credential exfiltration impact.

### 4. Submit the triage

```js
const payload = {
  priorities: [
    { service: 'PDF Export Engine', artifact_id: 'ART-02', exposure: 'internet_facing', exploit_status: 'active_or_poc' },
    { service: 'Auth Proxy', artifact_id: 'ART-01', exposure: 'internet_facing', exploit_status: 'active_or_poc' },
    { service: 'Billing API', artifact_id: 'ART-04', exposure: 'internet_facing', exploit_status: 'active_or_poc' }
  ]
};

const r = await fetch('/api/submit', {
  method: 'POST',
  credentials: 'same-origin',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(payload)
});
console.log(r.status, await r.text());
```

Response:

```json
{"status":"accepted","flag":"rni{simurgh_of_the_alborz}"}
```

The flag was submitted to CTFd (`challenge_id: 84`) and accepted as `correct` (350 points).

## Key Findings

- Correct priorities: ART-02 PDF Export Engine, ART-01 Auth Proxy, ART-04 Billing API.
- All three were internet-facing and had active/public PoC evidence.
- High-CVSS but unreachable/mitigated findings (ART-03, ART-05, ART-10) were decoys for CVSS-only triage.
- Flag: `rni{simurgh_of_the_alborz}`

## Lessons Learned

- Patch prioritization must combine CVSS with exposure, exploitability, and observed operational evidence.
- "Highest CVSS" is not the same as "highest real risk tonight."
- Network config and ops logs often contain the decisive triage evidence.

## Defensive Insights

- Use risk-based vulnerability management (CVSS + EPSS/exploit evidence + asset exposure + business impact).
- Track mitigations/feature flags: a vulnerable component that is disabled in prod is not the same as an actively exploited internet-facing service.
- Prioritize internet-facing services with confirmed exploitation or weaponized public PoCs.

## Related Files and Assets

| Path | Description |
| --- | --- |
| [../source-manifest.tsv](../source-manifest.tsv) | Event-level source inventory with SHA-256 digests. |
| [attachments/](attachments/) | Selected local evidence or notes for this challenge (if any). |

No original challenge archive was provided; evidence comes from the live dashboard APIs and the preserved solve record.

## References

- FIRST CVSS — https://www.first.org/cvss/
- CISA KEV Catalog (conceptual prioritization reference) — https://www.cisa.gov/known-exploited-vulnerabilities-catalog

## Original Source

- **Original source:** Live challenge dashboard at `https://emergency-patch-window.rnicomp.ir/` (CTFd challenge 84).
- **Original language/context:** Persian challenge prompt on the Sooud 2026 platform.
- **Materials used:** `/api/services`, per-service details, and `/api/submit` response.
- **Editorial note:** This writeup is an English reconstruction from the preserved solve record.

---

[Event README](../README.md) · [Repository README](../../README.md)
