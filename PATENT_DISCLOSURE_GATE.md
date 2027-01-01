# Patent & Public Disclosure Gate — `mushin-travel-dashboards-showcase`

**Current visibility posture:** **HOLD PRIVATE** until every box below is reviewed and signed off.

**Reason for hold:** Held PRIVATE pending Phase 5 review of attached UI screenshots/video recordings before flipping Public.

## Encapsulated Black Box (Must Remain Private)

- **Automated Media & Route Builder (fulfillment orchestration, payment webhook automation, route enrichment, and hosting lifecycle)**
- Production infrastructure-as-code, credentials, deployment endpoints, and raw/production datasets live exclusively in the private core repository.

## Pre-Public Sign-Off Checklist

- [ ] Verified that `README.md`, `openapi.yaml`, diagrams, and any demo GIF/video do **not** disclose *how* the novel technical mechanism works (protecting U.S. disclosure clocks and foreign filing rights).
- [ ] Confirmed any novel step is abstracted into a labeled black box or held private until a provisional filing date is locked in.
- [ ] Verified `python scripts/hygiene_scan.py` exited `0` with zero findings.
- [ ] Verified `pytest -q` passed on synthetic fixtures.
- [ ] Completed manual fresh-eye check on `git log --stat` and any embedded screenshots/recordings (no background file paths, env vars, or private URLs).
