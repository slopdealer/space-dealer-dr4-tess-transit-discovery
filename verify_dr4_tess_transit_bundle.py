"""Standalone zero-dependency verifier for Space Dealer AS-009 bundle."""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

PACK = Path(__file__).resolve().parent


def check(cond: bool, msg: str, results: list[tuple[bool, str]]) -> None:
    results.append((bool(cond), msg))
    print(f"[{'PASS' if cond else 'FAIL'}] {msg}")


def epoch_rv_fits() -> dict[str, tuple[float, float, float]]:
    """Weighted circular-orbit fit at the fixed transit period and epoch. Returns K, error on K, phase offset (deg) per TIC."""
    summ = list(csv.DictReader((PACK / "data" / "as009_epoch_rv_fold_summary.csv").open(encoding="utf-8")))
    meas = list(csv.DictReader((PACK / "data" / "as009_epoch_rv_measurements.csv").open(encoding="utf-8")))
    out = {}
    for s in summ:
        period, t0 = float(s["period_d"]), float(s["t0_bjd"])
        pts = [(float(m["bjd"]), float(m["rv_kms"]), float(m["rv_err_kms"])) for m in meas if m["tic"] == s["tic"]]
        n = [[0.0] * 3 for _ in range(3)]
        y = [0.0] * 3
        basis = []
        for t, v, e in pts:
            ph = 2 * math.pi * (t - t0) / period
            x = (1.0, math.sin(ph), math.cos(ph))
            basis.append((x, v, e))
            for i in range(3):
                y[i] += x[i] * v / e**2
                for j in range(3):
                    n[i][j] += x[i] * x[j] / e**2
        det = (n[0][0] * (n[1][1] * n[2][2] - n[1][2] * n[2][1]) - n[0][1] * (n[1][0] * n[2][2] - n[1][2] * n[2][0]) + n[0][2] * (n[1][0] * n[2][1] - n[1][1] * n[2][0]))
        inv = [[0.0] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                a, b = [r for r in range(3) if r != j], [c for c in range(3) if c != i]
                inv[i][j] = (-1) ** (i + j) * (n[a[0]][b[0]] * n[a[1]][b[1]] - n[a[0]][b[1]] * n[a[1]][b[0]]) / det
        beta = [sum(inv[i][j] * y[j] for j in range(3)) for i in range(3)]
        chi2 = sum(((v - sum(beta[i] * x[i] for i in range(3))) / e) ** 2 for x, v, e in basis)
        scale = max(1.0, math.sqrt(chi2 / (len(pts) - 3)))
        k = math.hypot(beta[1], beta[2])
        j1, j2 = beta[1] / k, beta[2] / k
        kerr = math.sqrt(j1 * j1 * inv[1][1] + 2 * j1 * j2 * inv[1][2] + j2 * j2 * inv[2][2]) * scale
        off = (math.degrees(math.atan2(-beta[2], -beta[1])) + 180.0) % 360.0 - 180.0
        out[s["tic"]] = (k, kerr, off)
    return out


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
    check(len(plats) == 4, "Original Bayesian validation table lists 4 Platinum-grade candidates (superseded by the epoch RV test)", results)
    check(all(t["gpu_smc_fpp"]["mc_upper_95_FPP"] <= 0.001 and t["gpu_smc_fpp"]["mc_upper_95_NFPP"] == 0.0 for t in plats), "Original table: all 4 carry FPP_95 <= 0.001 and NFPP_95 = 0.0 (photometry only)", results)

    fits = epoch_rv_fits()
    summ = {r["tic"]: r for r in csv.DictReader((PACK / "data" / "as009_epoch_rv_fold_summary.csv").open(encoding="utf-8"))}
    check(set(fits) == set(summ) and len(fits) == 4 and all(abs(fits[t][0] - float(summ[t]["k_kms"])) < 0.05 and abs(fits[t][1] - float(summ[t]["k_err_kms"])) < 0.05 for t in fits),
          "Epoch RV refit from the measurement table reproduces K and its error for all 4 candidates", results)
    k, ke, off = fits["146812393"]
    check(k / ke > 3.5 and abs(off) < 15.0, f"TIC 146812393 withdrawn: K = {k:.1f} +/- {ke:.1f} km/s, {off:+.0f} deg from the transit phase (stellar companion)", results)
    k, ke, off = fits["48068132"]
    check(k < 2.0 and k + 3 * ke < 3.5, f"TIC 48068132 retained: K = {k:.1f} +/- {ke:.1f} km/s, no stellar companion", results)
    check(all(fits[t][0] / fits[t][1] < 2.0 and fits[t][1] > 5.0 for t in ("190943559", "78685651")), "TIC 190943559 and TIC 78685651: no velocity constraint (K error above 5 km/s, no detection)", results)

    banned = ["H:\\Projects", "C:\\Users", "/opt/zkgolf", "\u2014", "AstroCore", "AstroGuard", "GPUceratops", "Shovel"]
    leaks = []
    for p in [q for q in PACK.rglob("*") if ".git" not in q.parts]:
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
