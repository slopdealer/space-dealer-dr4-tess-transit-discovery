# Space Dealer AS-009: Adversarial 8-Year TESS, WCS Pixel, Gaia DR4 RVS, and GPU-SMC Audit of Gaia DR4 Transit Candidates

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Register ID:** `AS-009` | **Web Paper:** https://slopdealer.com/research/papers/as-009/ | **Date:** 2026-12-06  

## Key Verified Findings

1. **60.2% Confirmed-Planet Period Aliasing in `gaiadr4.vari_planetary_transit`:** Across all **221** confirmed exoplanet hosts with orbital periods inside `gaiadr4.vari_planetary_transit` (`1,007` total rows), only **66 (29.9%)** match the true orbital period within 1%, **20 (9.0%)** hit an integer harmonic (`2x`, `0.5x`, `3x`, `1/3x`), **2 (0.9%)** fall within 1-5%, and **133 (60.2%)** carry non-harmonic spurious period aliases (median Gaia period `1.49 d` vs true `3.65 d`, driven by sparse sampling: median `10` vs `17` in-transit epochs). Blindly folding TESS or scheduling RV follow-up at the catalogued Gaia period misses ~60% of genuine planets.
2. **Full-Catalog Contamination Stress Test:** Auditing `gaiadr4.vari_planetary_transit` (`1,007` rows) and `gaiadr4.gaia_exoplanet_candidates` (`9,595` rows) flags `16` and `22` already-killed/ambiguous TESS FPs/APCs/FAs, `5` and `21` Gaia DR4 eclipsing binaries, `85` and `2,289` `spurious_signal >= 5 sigma` entries, and `62` (`6.2%`) and `7,228` (`75.3%`) `gaia_source.ruwe IS NULL` entries.
3. **Adversarial 8-Year TESS + 2D WCS TPF + Gaia RVS + GPU-SMC Vetting of 169 Bright (`G <= 13.8`) Uncatalogued Candidates (+ 12 Blind Controls):**
   - **Blind confirmed-planet controls:** `11 / 12` (`91.7%`) recovered in TESS (including blind BLS alias recovery on aliased confirmed planets like `WASP-33 b`, `TOI-778 b`, and `KELT-17 b`).
   - **Uncatalogued bright shortlist (`169` stars, `152` with TESS light curves):** `91` recover periodic TESS dips, of which **`59` (`64.8%`) are killed as eclipsing binaries**, **`25` (`27.5%`) are killed at Level 3 as off-target WCS pixel blends**, `1` is a prior VSX eclipsing binary, and `6` pass Level-2 + Level-3 vetting.
   - **Stage-3 GPU-SMC Bayesian Validation (`18`-scenario tempered-SMC with `x0.5/x2` prior robustness) + Gaia DR4 RVS/Rotation Cross-Check:** Downgrades `2` of the `6` (`TIC 439851134` killed at `FPP_95 = 0.805` as a `P_rot/2` rotational modulation harmonic of Gaia `P_rot = 26.38 d`; `TIC 205067995` held for crowded-field center-pixel review) and validates **4 Platinum bright giant-planet candidates** (`FPP_95 <= 0.00052`, `prior_max <= 0.00160`, `NFPP_95 = 0.0000`):
     - `Gaia DR4 4188862366637869056` (`TIC 48068132`, `G = 12.09`, `P = 1.9993 d`, `1.40 R_Jup`, `74.3 sigma`, `FPP_95 = 2.9e-5`, quiet Gaia DR4 RVS `RV_err = 0.60 km/s` across `39` transits; independently highlighted in Binnenfeld et al. 2026 `arXiv:2612.03385`)
     - `Gaia DR4 5622490972222910080` (`TIC 190943559`, `G = 12.50`, `P = 6.3265 d`, `1.47 R_Jup`, `41.0 sigma`, `FPP_95 = 5.2e-4`, 6.1-yr baseline, hot `7654 K` A/F host)
     - `Gaia DR4 2925716127016976000` (`TIC 78685651`, `G = 13.42`, `P = 9.6933 d`, `1.58 R_Jup`, `18.8 sigma`, `FPP_95 < 1e-4`, `0.6"` WCS centroid, 6.1-yr baseline, `8011 K` pulsating `delta Scuti` A-star host)
     - `Gaia DR4 5391265502266355328` (`TIC 146812393`, `G = 13.50`, `P = 9.7040 d`, `1.81 R_Jup`, `71.7 sigma`, `FPP_95 = 3.2e-5`, 7.0-yr baseline, quiet `RV_err = 1.31 km/s` across `71` Gaia RVs, fast `P_rot = 3.91 d` G-star with an outer `gaiadr4.nss_acceleration_astro` perturber)

## Quick Verification (Zero External Dependencies)

```bash
python verify_dr4_tess_transit_bundle.py
```
