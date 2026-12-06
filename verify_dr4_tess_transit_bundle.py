"""Standalone zero-dependency verifier for Space Dealer AS-009 bundle."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

PACK = Path(__file__).resolve().parent


def check(cond: bool, msg: str, results: list[tuple[bool, str]]) -> None:
    results.append((bool(cond), msg))
    print(f"[{'PASS' if cond else 'FAIL'}] {msg}")


def main() -> int:
    results: list[tuple[bool, str]] = []
    manifest = json.loads((PACK / "manifest_sha256.json").read_text(encoding="utf-8"))
    bad = [r for r, h in manifest["files"].items() if not (PACK / r).is_file() or hashlib.sha256((PACK / r).read_bytes()).hexdigest() != h]
    check(len(bad) == 0, f"SHA-256 manifest verified across {len(manifest['files'])} files", results)

    s1 = json.loads((PACK / "data" / "as009_stage1_summary.json").read_text(encoding="utf-8"))
    s2 = json.loads((PACK / "data" / "as009_stage2_vetting_summary.json").read_text(encoding="utf-8"))
    s3 = json.loads((PACK / "data" / "as009_stage3_gpu_smc_summary.json").read_text(encoding="utf-8"))
    pa = json.loads((PACK / "data" / "as009_vpt_period_audit_summary.json").read_text(encoding="utf-8"))

    check(s1["vari_planetary_transit"]["total_rows"] == 1007, "Exact 1,007 gaiadr4.vari_planetary_transit rows audited", results)
    check(pa["n_vpt_confirmed_hosts"] == 221, "Exact 221 confirmed exoplanet hosts in period-alias audit", results)
    check(pa["counts"]["SPURIOUS_PERIOD_ALIAS"] == 133 and abs(pa["spurious_alias_pct"] - 60.18) < 0.05, "Confirmed 60.18% (133/221) spurious non-harmonic period alias rate", results)
    check(pa["counts"]["EXACT_1X_LT1PCT"] == 66, "Confirmed 29.86% (66/221) exact 1:1 period recovery rate", results)
    check(s2["controls_tested"] == 12 and s2["controls_recovered_in_tess"] == 11, "Blind confirmed-planet controls: 11/12 recovered in TESS", results)
    check(s2["uncat_bright_tested"] == 169 and s2["uncat_with_tess_lc"] == 152, "169 bright uncatalogued candidates tested (152 with TESS LCs)", results)
    check(s2["uncat_recovered_in_tess"] == 91, "91/152 uncatalogued candidates recovered periodic TESS dips", results)
    check(s2["status_breakdown_uncat"]["TESS_EB_OR_FP"] == 59, "59/91 killed as eclipsing binaries / photometric FPs", results)
    check(s2["status_breakdown_uncat"]["KILLED_LEVEL3"] == 25, "25/91 killed at Level 3 WCS TPF / blending audit", results)
    check(s2["n_tier1_new_planet_candidates"] == 6, "6 Stage-2 Tier-1 survivors entered Stage-3 GPU-SMC", results)

    plats = [t for t in s3["targets"] if not t["is_control"] and t["final_grade"] == "PLATINUM_GPU_SMC_VALIDATED_CANDIDATE"]
    check(len(plats) == 4, "Exactly 4 Platinum GPU-SMC validated candidates", results)
    check(all(t["gpu_smc_fpp"]["mc_upper_95_FPP"] <= 0.001 and t["gpu_smc_fpp"]["mc_upper_95_NFPP"] == 0.0 for t in plats), "All 4 Platinum candidates pass FPP_95 <= 0.001 and NFPP_95 = 0.0", results)

    banned = ["H:\\Projects", "C:\\Users", "/opt/zkgolf", "\u2014", "AstroCore", "AstroGuard", "GPUceratops", "Shovel"]
    leaks = []
    for p in PACK.rglob("*"):
        if p.is_file() and p.suffix.lower() in (".md", ".json", ".cff", ".py", ".csv") and p.name != "verify_dr4_tess_transit_bundle.py":
            t = p.read_text(encoding="utf-8", errors="ignore")
            for b in banned:
                if b in t:
                    leaks.append((p.name, b))
    check(len(leaks) == 0, f"Public hygiene clean (0 leaks; found {leaks})", results)

    passed = sum(1 for ok, _ in results if ok)
    print(f"SUMMARY: {passed}/{len(results)} PASS")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
