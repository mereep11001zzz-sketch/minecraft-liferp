"""Independently verify the UV-only R1 -> R2 delivery, without rebuilding models.

The inherited R1 geometry/support measurements remain labelled R1. Exact equality
of all non-UV JSON fields connects those measurements to R2 without presenting
them as a newly executed Minecraft or Blockbench test.
"""
from pathlib import Path
import copy
import hashlib
import json
import subprocess
from datetime import datetime
from zoneinfo import ZoneInfo

OUT = Path(__file__).resolve().parent.parent
REPO = OUT.parents[2]
BASE = "0dd5b28df4de311a0827138527cef2e1ef78d4bd"
SITES = ("futaiwa", "estuary", "coast", "volcano")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def non_uv(doc):
    result = copy.deepcopy(doc)
    for element in result["elements"]:
        for face in element.get("faces", {}).values():
            face.pop("uv", None)
    return result


def git_blob(p):
    rel = str(p.relative_to(REPO))
    expected = subprocess.check_output(["git", "rev-parse", f"{BASE}:{rel}"], cwd=REPO, text=True).strip()
    actual = subprocess.check_output(["git", "hash-object", str(p)], cwd=REPO, text=True).strip()
    return {"path": rel, "sha256": sha(p), "baseline_blob": expected, "current_blob": actual, "unchanged": expected == actual}


def main():
    old_validation = json.loads((OUT / "model-validation.json").read_text())
    rows = []
    for site in SITES:
        before = OUT / "models" / f"{site}-r1.bbmodel"
        after = OUT / "models" / f"{site}-r2.bbmodel"
        a, b = json.loads(before.read_text()), json.loads(after.read_text())
        old_row = next(row for row in old_validation["models"] if row["path"] == str(before.relative_to(OUT)))
        equal = non_uv(a) == non_uv(b)
        changed_faces = sum(f["uv"] != b["elements"][ei]["faces"][fi]["uv"]
                            for ei, e in enumerate(a["elements"]) for fi, f in e["faces"].items())
        rows.append({"site": site, "before": str(before.relative_to(OUT)), "after": str(after.relative_to(OUT)),
                     "before_sha256": sha(before), "after_sha256": sha(after),
                     "all_fields_except_uv_exactly_equal": equal,
                     "original_is_baseline_git_blob": git_blob(before)["unchanged"],
                     "inherited_r1_validation_hash_matches": sha(before) == old_row["sha256"],
                     "uv_changed_faces": changed_faces,
                     "geometry_and_material_change_count": 0 if equal else None})
    protected = sorted((OUT / "models").glob("cycle-*.bbmodel")) + sorted((OUT / "figures").glob("cycle-*.png"))
    protected += [OUT / "material-cycle.json", OUT / "material-cycle.md", OUT / "figures/material-sections.png"]
    baseline_rows = [git_blob(p) for p in protected]
    accepted = []
    for record in old_validation["accepted_input_files"]:
        p = REPO / record["path"]
        accepted.append({**record, "actual_sha256": sha(p), "unchanged_from_verified_r1_input": sha(p) == record["sha256"]})
    passed = (len(list((OUT / "models").glob("cycle-*.bbmodel"))) == 20
              and all(r["all_fields_except_uv_exactly_equal"] and r["original_is_baseline_git_blob"]
                      and r["inherited_r1_validation_hash_matches"] for r in rows)
              and all(r["unchanged"] for r in baseline_rows)
              and all(r["unchanged_from_verified_r1_input"] for r in accepted))
    result = {"version": "P01-R2-20261210", "starting_commit": BASE,
              "checked_at_jst": datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(),
              "method": "Full parsed JSON equality after removing only face.uv; original Git blob identity; donor hashes.",
              "models": rows, "preserved_material_assets": baseline_rows,
              "accepted_inputs": accepted, "all_preservation_checks_pass": passed,
              "inherited_support_evidence": {"file": "model-validation.json", "version": "P01-R1-20261210",
                  "new_measurement_performed": False,
                  "r2_connection": "Every non-UV model field is identical to the hashed R1 input. No collision/support geometry is edited."},
              "uv_quality_evidence": "uv-continuity-check.json",
              "not_claimed": ["Style Guide acceptance", "Blockbench editor validation", "Minecraft runtime", "adoption", "all following phases updated"]}
    (OUT / "revision-validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"preservation_pass": passed, "models": len(rows), "material_assets": len(baseline_rows), "accepted_inputs": len(accepted)}))
    if not passed:
        raise SystemExit("Preservation verification failed")


if __name__ == "__main__":
    main()
