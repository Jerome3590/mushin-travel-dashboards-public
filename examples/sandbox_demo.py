#!/usr/bin/env python3
"""Zero-dependency synthetic sandbox demo validating the travel dashboard manifest contract."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from examples.resilient_client import validate_required_fields  # noqa: E402

FIXTURE_PATH = ROOT / "fixtures" / "synthetic_sample.json"
REQUIRED_TOP_KEYS = ("schema_version", "synthetic", "scenario", "records")
REQUIRED_RECORD_KEYS = (
    "record_id",
    "stop_label",
    "checkout_path",
    "trip_kind",
    "upload_source",
    "exif_summary",
    "delivery_state",
)
REQUIRED_EXIF_KEYS = ("photo_count", "gps_matched", "manual_placements")
REQUIRED_DELIVERY_KEYS = ("pipeline_stage", "hosting_years", "passcode_enabled")


def load_synthetic_response(path: Path = FIXTURE_PATH) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    validate_required_fields(data, REQUIRED_TOP_KEYS)
    if data.get("synthetic") is not True:
        raise ValueError("Fixture must be explicitly marked synthetic=true")
    checkout_paths: set[str] = set()
    trip_kinds: set[str] = set()
    for rec in data["records"]:
        validate_required_fields(rec, REQUIRED_RECORD_KEYS)
        validate_required_fields(rec["exif_summary"], REQUIRED_EXIF_KEYS)
        validate_required_fields(rec["delivery_state"], REQUIRED_DELIVERY_KEYS)
        checkout_paths.add(rec["checkout_path"])
        trip_kinds.add(rec["trip_kind"])
    return {
        "status": "ok",
        "schema_version": data["schema_version"],
        "synthetic": True,
        "scenario": data["scenario"],
        "record_count": len(data["records"]),
        "checkout_paths_covered": sorted(checkout_paths),
        "trip_kinds_covered": sorted(trip_kinds),
        "sample_records": data["records"],
    }


def main() -> int:
    response = load_synthetic_response()
    print(json.dumps(response, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
