"""Generate 2 publication-grade 300-DPI figures for AS-009 (Gaia DR4 x 8-Year TESS Transit Discovery & Period-Alias Audit).
Strict public editorial hygiene: zero internal codenames, zero em-dashes.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.ndimage import median_filter

HUNT_DIR = Path(__file__).resolve().parent.parent / "data"
S86C_DIR = HUNT_DIR.parent / "self_lensing_hunter"
sys.path.insert(0, str(S86C_DIR))
from sl_engine import load_lightcurve_fits  # type: ignore

PLOT_DIR = HUNT_DIR / "plots"
PLOT_DIR.mkdir(parents=True, exist_ok=True)
LC_CACHE = HUNT_DIR / "cache" / "tess_lcs"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "savefig.dpi": 300,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def make_fig1() -> None:
    df_per = pd.read_csv(HUNT_DIR / "as009_vpt_confirmed_planet_period_audit.csv")
    s2 = json.loads((HUNT_DIR / "as009_stage2_vetting_summary.json").read_text(encoding="utf-8"))
    s3 = json.loads((HUNT_DIR / "as009_stage3_gpu_smc_summary.json").read_text(encoding="utf-8"))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.5), gridspec_kw={"width_ratios": [1.08, 1.0]})

    # Panel A: Gaia DR4 vs NEA orbital period across 221 confirmed planets
    cls_cfg = [
        ("SPURIOUS_PERIOD_ALIAS", "Spurious non-harmonic alias", "#C0392B", "x", 36, 0.85),
        ("HARMONIC_INTEGER_ALIAS", "Integer harmonic (2x, 0.5x, 3x)", "#D68910", "^", 38, 0.9),
        ("NEAR_1X_1_TO_5PCT", "Near 1:1 (1-5%)", "#5D6D7E", "s", 34, 0.85),
        ("EXACT_1X_LT1PCT", "Exact 1:1 (<1%)", "#138D75", "o", 38, 0.92),
    ]
    xs = np.logspace(-0.5, 2.1, 200)
    ax1.plot(xs, xs, "--", color="#138D75", lw=1.2, alpha=0.55, zorder=1)
    ax1.plot(xs, 2.0 * xs, ":", color="#D68910", lw=1.0, alpha=0.55, zorder=1)
    ax1.plot(xs, 0.5 * xs, ":", color="#D68910", lw=1.0, alpha=0.55, zorder=1)
    for cls, lab, col, mk, sz, alp in cls_cfg:
        sub = df_per[df_per["period_class"] == cls]
        n_c = len(sub)
        pct = 100.0 * n_c / len(df_per)
        ax1.scatter(sub["p_nea_d"], sub["p_gaia_d"], c=col, marker=mk, s=sz, alpha=alp,
                    label=f"{lab}: {n_c} ({pct:.1f}%)", zorder=3)

    ax1.set_xscale("log")
    ax1.set_yscale("log")
    ax1.set_xlim(0.35, 130)
    ax1.set_ylim(0.35, 130)
    ax1.set_xlabel("NASA Exoplanet Archive Confirmed Period (days)")
    ax1.set_ylabel("Gaia DR4 vari_planetary_transit Period (days)")
    ax1.set_title("A. Confirmed-Planet Period Aliasing in Gaia DR4 (N = 221)")
    ax1.grid(True, which="major", alpha=0.22, lw=0.7)
    ax1.legend(loc="upper left", fontsize=8.6, frameon=True, facecolor="white", framealpha=0.94, edgecolor="#D5D8DC")

    med_ex = df_per.loc[df_per["period_class"] == "EXACT_1X_LT1PCT", "num_in_transit"].median()
    med_sp = df_per.loc[df_per["period_class"] == "SPURIOUS_PERIOD_ALIAS", "num_in_transit"].median()
    ax1.text(
        0.97, 0.05,
        f"60.2% (133/221) carry non-harmonic aliases\nMedian Gaia in-transit epochs:\nExact 1:1 = {med_ex:.0f}  vs  Spurious = {med_sp:.0f}",
        transform=ax1.transAxes, ha="right", va="bottom", fontsize=8.5,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#FDEDEC", edgecolor="#C0392B", lw=0.9),
    )

    # Panel B: End-to-end TESS + WCS TPF + GPU-SMC Vetting Funnel
    n_plat = sum(1 for t in s3["targets"] if not t["is_control"] and t["final_grade"] == "PLATINUM_GPU_SMC_VALIDATED_CANDIDATE")
    sb = s2["status_breakdown_uncat"]
    labels = [
        "Bright uncatalogued\nDR4 shortlist (G <= 13.8)",
        "TESS light curve\navailable (SPOC/QLP)",
        "Recovered periodic dip\nin 8-yr TESS",
        "Killed: TESS EB / FP\n(sec. ecl., odd/even, Rp)",
        "Killed: L3 WCS TPF\noff-target / blends",
        "Stage-2 clean survivors\n(0 archival / TPF kills)",
        "Platinum GPU-SMC\nvalidated (FPP_95 <= 0.0005)",
    ]
    vals = [
        s2["uncat_bright_tested"],
        s2["uncat_with_tess_lc"],
        s2["uncat_recovered_in_tess"],
        sb.get("TESS_EB_OR_FP", 0),
        sb.get("KILLED_LEVEL3", 0),
        s2["n_tier1_new_planet_candidates"],
        n_plat,
    ]
    colors = ["#2E4053", "#2874A6", "#1F618D", "#C0392B", "#E67E22", "#239B56", "#0E6251"]
    y = np.arange(len(labels))[::-1]
    bars = ax2.barh(y, vals, color=colors, height=0.64, edgecolor="none", alpha=0.92)
    ax2.set_yticks(y)
    ax2.set_yticklabels(labels, fontsize=8.8)
    ax2.set_xlim(0, 200)
    ax2.set_xlabel("Number of Gaia DR4 Candidate Host Stars")
    ax2.set_title("B. Adversarial TESS + WCS TPF + GPU-SMC Vetting Funnel")
    ax2.grid(True, axis="x", alpha=0.22, lw=0.7)
    for bar, v in zip(bars, vals):
        ax2.text(v + 3.2, bar.get_y() + bar.get_height() / 2.0, f"{v}", va="center", ha="left", fontsize=9.5, fontweight="bold", color="#1C2833")

    n_ctrl_rec = s2["controls_recovered_in_tess"]
    n_ctrl_tot = s2["controls_tested"]
    ax2.text(
        0.97, 0.06,
        f"Blind confirmed-planet controls:\n{n_ctrl_rec}/{n_ctrl_tot} ({100*n_ctrl_rec/n_ctrl_tot:.1f}%) TESS recovery\nAll 4 Platinum hits: NFPP_95 = 0.0000",
        transform=ax2.transAxes, ha="right", va="bottom", fontsize=8.5,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#E8F8F5", edgecolor="#138D75", lw=0.9),
    )

    fig.tight_layout(pad=1.6)
    fig.savefig(PLOT_DIR / "fig1_dr4_transit_period_alias_and_funnel.png", dpi=300)
    fig.savefig(PLOT_DIR / "fig1_dr4_transit_period_alias_and_funnel.pdf")
    plt.close(fig)
    print("Saved fig1_dr4_transit_period_alias_and_funnel.png/.pdf", flush=True)


def load_phase_folded(cand_s2: dict, P: float, t0: float, dur_d: float):
    tic = int(cand_s2["tic"])
    t_list, f_list = [], []
    for s in cand_s2.get("sectors_loaded", []):
        sec = int(s["sector"])
        prov = str(s["prov"]).lower().replace("-", "_")
        fp = LC_CACHE / f"tic{tic}_s{sec:04d}_{prov}.fits"
        if not fp.is_file():
            continue
        lc = load_lightcurve_fits(fp)
        t = np.asarray(lc["t_bjd"], dtype=np.float64)
        fl = 1.0 + np.asarray(lc["y_rel"], dtype=np.float64)
        cad = float(lc.get("texp_d", 10.0 / 1440.0))
        ph = ((t - t0 + 0.5 * P) % P) - 0.5 * P
        in_tr = np.abs(ph) <= max(0.75 * dur_d, 0.04)
        win_n = int(max(11, min(301, round(max(0.5, 5.0 * dur_d) / max(cad, 1e-4)))))
        if win_n % 2 == 0:
            win_n += 1
        fl_oot = fl.copy()
        if (~in_tr).sum() >= 10:
            fl_oot[in_tr] = np.interp(t[in_tr], t[~in_tr], fl[~in_tr])
        base = median_filter(fl_oot, size=win_n, mode="nearest")
        norm = fl / np.where(base > 0, base, 1.0)
        t_list.append(t)
        f_list.append(norm)
    t_all = np.concatenate(t_list)
    f_all = np.concatenate(f_list)
    ph_h = ((((t_all - t0 + 0.5 * P) % P) - 0.5 * P) * 24.0)
    return ph_h, f_all


def make_fig2() -> None:
    s2 = json.loads((HUNT_DIR / "as009_stage2_vetting_summary.json").read_text(encoding="utf-8"))
    s3 = json.loads((HUNT_DIR / "as009_stage3_gpu_smc_summary.json").read_text(encoding="utf-8"))
    s2_by_id = {str(x["source_id"]): x for x in s2["tier1_new_planet_candidates"]}
    plats = [t for t in s3["targets"] if not t["is_control"] and t["final_grade"] == "PLATINUM_GPU_SMC_VALIDATED_CANDIDATE"]
    plats.sort(key=lambda x: float(x["gmag"]))

    fig, axes = plt.subplots(2, 2, figsize=(13.2, 8.6))
    axes_flat = axes.ravel()

    notes = {
        "4188862366637869056": "RV_err = 0.60 km/s (n=39) | Also in DR4 release paper",
        "5622490972222910080": "6.1-yr TESS baseline (4 sectors) | Hot A/F host (7654 K)",
        "2925716127016976000": "0.6\" WCS centroid | Pulsating delta-Scuti A host (8011 K)",
        "5391265502266355328": "RV_err = 1.31 km/s (n=71) | Outer nss_acceleration_astro",
    }

    for ax, t3 in zip(axes_flat, plats[:4]):
        sid = str(t3["source_id"])
        c2 = s2_by_id[sid]
        P = float(t3["p_locked_d"])
        t0 = float(t3["t0_locked_bjd"])
        dur_h = float(c2.get("dur_gaia_h", 3.5))
        ph_h, fl = load_phase_folded(c2, P, t0, dur_h / 24.0)
        half_win = max(5.5, 2.2 * dur_h)
        m = np.abs(ph_h) <= half_win
        ph_w, fl_w = ph_h[m], fl[m]

        ax.scatter(ph_w, fl_w, s=6, color="#95A5A6", alpha=0.28, rasterized=True, zorder=1)
        # Binned phase curve
        edges = np.linspace(-half_win, half_win, 41)
        bx, by, be = [], [], []
        for lo, hi in zip(edges[:-1], edges[1:]):
            bm = (ph_w >= lo) & (ph_w < hi)
            if bm.sum() >= 3:
                bx.append(0.5 * (lo + hi))
                by.append(float(np.median(fl_w[bm])))
                mad = 1.4826 * float(np.median(np.abs(fl_w[bm] - np.median(fl_w[bm]))))
                be.append(mad / np.sqrt(bm.sum()))
        ax.errorbar(bx, by, yerr=be, fmt="o", ms=4.8, color="#154360", ecolor="#2980B9", elinewidth=1.1, capsize=1.5, zorder=4)
        ax.axhline(1.0, color="#7F8C8D", ls="--", lw=0.9, alpha=0.7, zorder=2)

        depth_frac = float(t3["depth_ppm"]) / 1e6
        min_by = float(np.min(by)) if len(by) else (1.0 - depth_frac)
        ymin = min(1.0 - max(1.75 * depth_frac, 0.014), min_by - max(0.0065, 0.45 * (1.0 - min_by)))
        ymax = 1.0 + max(0.65 * depth_frac, 0.0065)
        ax.set_ylim(ymin, ymax)
        ax.set_xlim(-half_win, half_win)
        ax.set_xlabel("Orbital Phase From Mid-Transit (hours)")
        ax.set_ylabel("Normalized TESS Flux")
        ax.set_title(f"Gaia DR4 {sid}  (TIC {t3['tic']}, G = {t3['gmag']:.2f})", fontsize=10.5)
        ax.grid(True, alpha=0.22, lw=0.6)

        fpp95 = t3["gpu_smc_fpp"]["mc_upper_95_FPP"]
        pmax = t3["gpu_smc_fpp"]["fpp_prior_max"]
        top_txt = (
            f"P = {P:.4f} d  |  Depth = {t3['depth_ppm']/1e4:.2f}%  |  SNR_cal = {t3['snr_cal']:.1f}s\n"
            f"Rp = {t3['rp_rjup']:.2f} R_Jup  |  FPP_95 = {fpp95:.4f} (x0.5/x2 max = {pmax:.4f})"
        )
        ax.text(
            0.03, 0.96, top_txt, transform=ax.transAxes, ha="left", va="top", fontsize=8.2,
            bbox=dict(boxstyle="round,pad=0.32", facecolor="#EBF5FB", edgecolor="#2874A6", lw=0.8),
        )
        ax.text(
            0.50, 0.04, notes.get(sid, ""), transform=ax.transAxes, ha="center", va="bottom", fontsize=8.1,
            bbox=dict(boxstyle="round,pad=0.28", facecolor="#FEF9E7", edgecolor="#B7950B", lw=0.75),
        )

    fig.suptitle("Phase-Folded 8-Year TESS Light Curves of the 4 Platinum GPU-SMC Validated Gaia DR4 Candidates", fontsize=12.5, fontweight="bold", y=0.995)
    fig.tight_layout(rect=[0, 0, 1, 0.97], pad=1.4)
    fig.savefig(PLOT_DIR / "fig2_platinum_dr4_tess_discoveries.png", dpi=300)
    fig.savefig(PLOT_DIR / "fig2_platinum_dr4_tess_discoveries.pdf")
    plt.close(fig)
    print("Saved fig2_platinum_dr4_tess_discoveries.png/.pdf", flush=True)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
