# Patent & Public Disclosure Gate — `mushin-travel-dashboards-public`

**Current visibility posture:** **PUBLIC REPOSITORY** (updated **2027-01-01** to diagram publicly visible UX workflows and dual-path intake while keeping fulfillment, webhooks, and infrastructure strictly encapsulated).

## Publicly Documented (User-Facing UX & Contracts)

- Unified 9-item chronological navigation banner and progressive disclosure workflow
- Dual checkout/intake paths (**Direct Free Preview → Stripe** vs. **Marketplace Order #**), **One-Place (Phase 0)** vs. **Multi-Place**, and **Phone Photo Batches** vs. **`.zip`**
- Sanitized `/v1/trips/preview-manifest` OpenAPI contract and 100% synthetic fixture

## Encapsulated Private Core (Must Remain Private)

- **Automated Media & Route Builder** (fulfillment orchestration, payment webhook automation, route enrichment, video reel rendering)
- Seller Admin dashboard source, presigned upload Lambda handlers, deployment IaC, credentials, and customer uploads/passcodes

## Pre-Merge Sign-Off Checklist (Required for Every Future PR)

- [x] Verified that `README.md`, `openapi.yaml`, diagrams, and fixtures do **not** disclose backend automation, webhook logic, private endpoints, or customer trips.
- [x] Confirmed fulfillment and infrastructure internals remain encapsulated inside the private core repository.
- [x] Verified `python scripts/hygiene_scan.py` exited `0` with zero findings.
- [x] Verified `pytest -q` passed on synthetic fixtures.
- [x] Completed manual fresh-eye check on `git log --stat` and any newly added screenshots/recordings.
