        # Interactive Travel Dashboards SaaS — Public Showcase

        > **Boundary notice:** This repository is a **sanitized public-ready showcase** built with zero shared Git history from its private core repository. All fixtures are 100% synthetic, and proprietary algorithms are abstracted as a labeled black box. See [`PATENT_DISCLOSURE_GATE.md`](PATENT_DISCLOSURE_GATE.md) before flipping visibility to Public.

        ---

        ## 1. Problem & Impact Summary

        Travelers capture hundreds of geotagged photos that remain scattered in camera rolls without route context or clean private sharing. This serverless web platform turns photo metadata into unlisted, passcode-optional interactive route maps through a guided multi-step upload studio.

        **Key outcomes:**
        - Zero-idle-cost serverless architecture powering guided photo intake, preview generation, and static map hosting
- Progressive role-based UX separating direct preview checkout from marketplace order fulfillment
- Client-side metadata pre-scanning that catches missing GPS/timestamps before users upload large archives

        ---

        ## 2. High-Level Architecture (Black-Box View)

        ```mermaid
        flowchart LR
  USER["Traveler Browser<br/>(Client-Side Pre-Scan)"] --> CDN["Static Frontend & CDN<br/>(Guided Upload Studio)"]
  CDN --> GW["API Gateway<br/>(Throttling & CORS)"]
  GW --> ENG["Black-Box:<br/>Automated Media & Route Builder"]
  ENG --> HOST["Unlisted Hosted Map<br/>(Optional Passcode)"]
        ```

        *Encapsulated private component:* **Automated Media & Route Builder (fulfillment orchestration, payment webhook automation, route enrichment, and hosting lifecycle)**.

        ---

        ## 3. 60–90 Second Demo Walkthrough (Synthetic Data)

        1. Walk through the chronological landing flow (Overview → Use Cases → Packages → How to order).
2. Switch between Direct Preview and Marketplace buyer workflows inside the guided studio.
3. Inspect a synthetic sample trip response with fictional coordinates and timestamps.

        *(Screen recordings and screenshots added here must use synthetic data only, skipping IDE views, config files, and raw payload/header tabs.)*

        ---

        ## 4. General Engineering Trade-offs

        - **Client-side EXIF pre-scan vs. server-side validation only:** Surfaces missing location metadata instantly and cuts unnecessary upload bandwidth.
- **Static CDN hosting for delivered maps vs. dynamic app servers:** Keeps per-trip hosting cost near zero while supporting multi-year retention terms.
- **Closed fulfillment pipeline:** Isolates payment webhooks, customer uploads, and route-generation automation inside private backend infrastructure.

        ---

        ## 5. Sandbox Contract & Quickstart

        - **API Contract (I/O only):** [`openapi.yaml`](openapi.yaml)
        - **Synthetic Fixture:** [`fixtures/synthetic_sample.json`](fixtures/synthetic_sample.json)
        - **Runnable Sandbox Demo:** [`examples/sandbox_demo.py`](examples/sandbox_demo.py)
        - **Domain-Agnostic Engineering Sample:** [`examples/resilient_client.py`](examples/resilient_client.py)
        - **Automated Hygiene Gate:** [`scripts/hygiene_scan.py`](scripts/hygiene_scan.py) + [`.github/workflows/hygiene-gate.yml`](.github/workflows/hygiene-gate.yml)

        ```bash
        # Run synthetic sandbox contract demo
        python examples/sandbox_demo.py

        # Run hygiene leak scanner (must exit 0)
        python scripts/hygiene_scan.py

        # Run unit & contract tests
        pytest -q
        ```
