# Interactive Travel Dashboards SaaS — Public

> **Boundary notice:** This repository is a **sanitized public repository** built with zero shared Git history from its private core repository. Publicly visible user workflows, UX patterns, and API I/O contracts are documented openly; proprietary fulfillment orchestration, payment webhook automation, route enrichment, video reel rendering, production IaC, Seller Admin code, and customer uploads remain encapsulated in the private core repository. See [`PATENT_DISCLOSURE_GATE.md`](PATENT_DISCLOSURE_GATE.md) for ongoing disclosure guardrails.

---

## 1. Problem & Impact Summary

Travelers capture hundreds of geotagged photos that stay buried in camera rolls without route context or clean private sharing. Existing travel apps force manual pin placement or push users into public social feeds.

This serverless platform converts geotagged photo batches (or `.zip` archives) into **unlisted, passcode-optional interactive route maps** through a guided, progressive-disclosure intake studio that supports both **Direct Website (Free Preview → Stripe)** and **Marketplace Order #** fulfillment workflows.

**Key outcomes:**
- Dual-path checkout & intake supporting both **Free Watermarked Preview → Direct Stripe** and **Marketplace Order #** buyers in one unified Upload Studio
- Client-side EXIF GPS & timestamp pre-scan detecting missing metadata before large uploads hit the cloud
- Static CDN-hosted delivered maps with near-zero per-trip standing cost and optional passcode gating
- Chronological, conflict-free progressive disclosure across 7 unified navigation pages (`1024px–1440px` single-row header)

---

## 2. High-Level Architecture & User Workflow Diagram

```mermaid
flowchart TD
  subgraph P1["1 · Guided Discovery & Progressive Disclosure"]
    A1["Unified 9-Item Top Banner<br/>(Overview → Use Cases → Packages →<br/>How to order → Photos → Privacy → About & FAQ)"] --> A2["Instant Reset Overview /<br/>Chronological Section Navigation"]
    A2 --> A3["How to Order Unlocks<br/>Start With Your Role<br/>(Direct Preview · Marketplace · Privacy)"]
  end

  subgraph P2["2 · Dual Checkout & Intake Studio (7 Steps)"]
    A3 --> B1["Direct Website Path<br/>(Free Watermarked Preview → Stripe)"]
    A3 --> B2["Marketplace Buyer Path<br/>(Order # Pre-Filled → Upload)"]
    B1 --> B3["Client-Side EXIF Pre-Scan<br/>(GPS & Timestamp Validation)"]
    B2 --> B3
    B3 --> B4["Trip Mode Gate<br/>(One-Place Phase 0 vs. Multi-Place)"]
    B4 --> B5["Phone Photo Batches or .zip<br/>+ Non-GPS Placement Fixes + Passcode"]
  end

  subgraph P3["3 · Black-Box Fulfillment Core (Private Repo)"]
    B5 --> C1["Proprietary Media & Route Builder<br/>Payment Webhooks · Route Enrichment ·<br/>Video Reel Rendering · Seller Admin Ops"]
  end

  subgraph P4["4 · Static Delivery & Lifecycle"]
    C1 --> D1["Unlisted Interactive Route Map<br/>(Static CDN · Light/Dark Theme)"]
    C1 --> D2["Optional Passcode Gate &<br/>Multi-Year Hosting Term"]
    C1 --> D3["Live 5-Stage Status Tracking<br/>(Upload Needed → Ready)"]
  end

  subgraph P5["5 · Separate Consulting & Governance"]
    A1 -. "Separated behind divider" .-> E1["Future-Trip Planning Service<br/>(Email Quote · Separate Module)"]
    D1 --> E2["OpenAPI Contract Validation<br/>+ Hygiene Gate (pytest)"]
  end

  style P1 fill:#eef4ff,stroke:#3b5b92
  style P2 fill:#fff6ea,stroke:#c27803
  style P3 fill:#f3f4f6,stroke:#6b7280,stroke-dasharray: 5 5
  style P4 fill:#eefaf4,stroke:#2e7d5b
  style P5 fill:#f5efff,stroke:#6b3fa0
```

*Encapsulated private component:* **Automated Media & Route Builder** (proprietary fulfillment orchestration, payment webhook automation, route enrichment, narrated video reel rendering, Seller Admin portal, deployment IaC, and customer media storage).

---

## 3. Workflow Layers: Public UX/Contract vs. Private Core Boundary

| Layer | Publicly Documented UX & Patterns | Private Core Boundary |
| :--- | :--- | :--- |
| **Discovery & Progressive Disclosure** | Unified 9-item chronological top banner across landing, upload, planning, and legal pages; `Start With Your Role` hidden until **How to order**; instant `Overview` reset; role × `Show all` conflict-free invariants | Production analytics, conversion experiments, domain routing configs, and live host assets |
| **Guided 7-Step Upload Studio** | **Direct Preview → Stripe** (`$178` Signature + 5-yr hosting bundle, optional `+$29` Narrated Video Reel) vs. **Marketplace Buyer** (`$79 / $129 / $189`); **One-Place (Phase 0)** auto-skips phases/legs; **Phone Photo Batches** vs. **`.zip`** upload; client-side EXIF pre-scan; 6-card pre-flight review; live 5-stage tracking | Presigned upload Lambda handlers, Stripe checkout session/webhook handlers, DynamoDB order state machine, and customer photo archives |
| **Fulfillment & Map Delivery** | Unlisted static map layout (hero stats, interactive map with phase filters, phase cards with sunrise/sunset headers, optional passcode) and separate email-quote **Travel Planning** module | Route geocoding/enrichment scripts, thumbnail/EXIF build pipeline, video reel synthesis, passcode baker, and automated Seller Admin deploy CLI |

---

## 4. 60–90 Second Demo Walkthrough (Synthetic Data)

1. Run `python examples/sandbox_demo.py` to inspect a synthetic multi-path trip preview manifest (`fixtures/synthetic_sample.json`).
2. Compare the **Direct Website** (`preview_stripe`, `onlocation` Phase 0) vs. **Marketplace Buyer** (`marketplace_order`, `routed` multi-place) intake records, including EXIF GPS status and non-GPS placement flags.
3. Walk through the chronological landing → Upload Studio → 5-stage status progression using fictional stop labels only (no live customer trips, admin portals, webhook payloads, or IDE tabs).

---

## 5. General Engineering Trade-offs

- **Client-side EXIF pre-scan vs. server-only validation:** Catches missing GPS/timestamps instantly in the browser and avoids wasting upload bandwidth on unusable archives.
- **Static CDN delivery vs. dynamic app servers:** Keeps multi-year per-trip hosting cost near zero while maintaining fast global map loads and clean unlisted URLs.
- **Progressive disclosure over crowded single-screen forms:** Reveals role selectors and multi-place itinerary tables only when needed, cutting cognitive overhead and form abandonment.
- **Closed fulfillment boundary:** Isolates payment webhooks, customer media processing, and infrastructure templates inside the private core repository while exposing a clean OpenAPI preview manifest contract.

---

## 6. Sandbox Contract & Quickstart

- **API Contract (I/O only):** [`openapi.yaml`](openapi.yaml) (`POST /v1/trips/preview-manifest`)
- **Synthetic Fixture:** [`fixtures/synthetic_sample.json`](fixtures/synthetic_sample.json)
- **Runnable Sandbox Demo:** [`examples/sandbox_demo.py`](examples/sandbox_demo.py)
- **Domain-Agnostic Engineering Sample:** [`examples/resilient_client.py`](examples/resilient_client.py)
- **Automated Hygiene Gate:** [`scripts/hygiene_scan.py`](scripts/hygiene_scan.py) + [`.github/workflows/hygiene-gate.yml`](.github/workflows/hygiene-gate.yml)

```bash
# Run synthetic travel dashboard manifest demo
python examples/sandbox_demo.py

# Run hygiene leak scanner (must exit 0)
python scripts/hygiene_scan.py

# Run unit & contract tests
pytest -q
```
