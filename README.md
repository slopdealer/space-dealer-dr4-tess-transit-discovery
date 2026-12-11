# An 8-year TESS, pixel-level, Gaia DR4 radial-velocity and Bayesian false-positive audit of Gaia DR4 planetary transit candidates (AS-009)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Register ID:** `AS-009` | **Web Paper:** https://slopdealer.com/research/papers/as-009/ | **Date:** 2026-12-06  

> **Correction (9 December 2026).** One of the four giant-planet candidates reported below, `TIC 146812393` (`Gaia DR4 5391265502266355328`), is withdrawn. Gaia DR4 epoch radial velocities show a semi-amplitude of `10.3 +/- 2.5 km/s` at the transit period, in phase with the transits, so the companion is a low-mass star of about `0.11 M_sun`, not a planet. The source is listed among the excluded sources of Binnenfeld et al. 2026 (`arXiv:2612.03385`, Table 3, reason "Gaia RVs"), and we thank the authors of that study for reporting the problem. The original release read the catalogue column `radial_velocity_error` as a measure of velocity scatter. It is the uncertainty of the combined velocity and says nothing about variability. Two further candidates, `TIC 190943559` and `TIC 78685651`, have no usable velocity constraint and are downgraded to unvalidated transit candidates. `TIC 48068132` keeps its status. See the section "Correction: epoch radial-velocity test" below.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

> **Standard checks notice (9 December 2026).** Notes are added for 4 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `data/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `data/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Key Verified Findings

1. **60.2% Confirmed-Planet Period Aliasing in `gaiadr4.vari_planetary_transit`:** Across all **221** confirmed exoplanet hosts with orbital periods inside `gaiadr4.vari_planetary_transit` (`1,007` total rows), only **66 (29.9%)** match the true orbital period within 1%, **20 (9.0%)** hit an integer harmonic (`2x`, `0.5x`, `3x`, `1/3x`), **2 (0.9%)** fall within 1-5%, and **133 (60.2%)** carry non-harmonic spurious period aliases (median Gaia period `1.49 d` vs true `3.65 d`, driven by sparse sampling: median `10` vs `17` in-transit epochs). Blindly folding TESS or scheduling RV follow-up at the catalogued Gaia period misses ~60% of genuine planets.
2. **Full-Catalog Contamination Stress Test:** Auditing `gaiadr4.vari_planetary_transit` (`1,007` rows) and `gaiadr4.gaia_exoplanet_candidates` (`9,595` rows) flags `16` and `22` already-killed/ambiguous TESS FPs/APCs/FAs, `5` and `21` Gaia DR4 eclipsing binaries, `85` and `2,289` `spurious_signal >= 5 sigma` entries, and `62` (`6.2%`) and `7,228` (`75.3%`) `gaia_source.ruwe IS NULL` entries.
3. **Adversarial 8-Year TESS + 2D WCS TPF + Gaia RVS + SMC Vetting of 169 Bright (`G <= 13.8`) Candidates (+ 12 Blind Controls):**
   - **Blind confirmed-planet controls:** `11 / 12` (`91.7%`) recovered in TESS (including blind BLS alias recovery on aliased confirmed planets like `WASP-33 b`, `TOI-778 b`, and `KELT-17 b`).
   - **Uncatalogued bright shortlist (`169` stars, `152` with TESS light curves):** `91` recover periodic TESS dips, of which **`59` (`64.8%`) are killed as eclipsing binaries**, **`25` (`27.5%`) are killed at Level 3 as off-target WCS pixel blends**, `1` is a prior VSX eclipsing binary, and `6` pass Level-2 + Level-3 vetting.
   - **Stage-3 SMC Bayesian Validation (`18`-scenario tempered-SMC with `x0.5/x2` prior robustness) + Gaia DR4 RVS/Rotation Cross-Check:** Downgrades `2` of the `6` (`TIC 439851134` killed at `FPP_95 = 0.805` as a `P_rot/2` rotational modulation harmonic of Gaia `P_rot = 26.38 d`; `TIC 205067995` held for crowded-field center-pixel review) and graded **4 bright giant-planet candidates** as (`FPP_95 <= 0.00052`, `prior_max <= 0.00160`, `NFPP_95 = 0.0000`). **Corrected 9 December 2026:** a Gaia DR4 epoch radial-velocity test leaves `1` candidate with velocity support, `2` with no velocity constraint, and `1` withdrawn as a stellar companion:
     - `Gaia DR4 4188862366637869056` (`TIC 48068132`, `G = 12.09`, `P = 1.9993 d`, `1.40 R_Jup`, `74.3 sigma`, `FPP_95 = 2.9e-5`, Gaia DR4 epoch RVs flat at the transit period, `K = 0.5 +/- 0.7 km/s` from `39` epochs, 3-sigma upper limit about `18 M_Jup`: **remains a giant-planet candidate**; independently highlighted in Binnenfeld et al. 2026 `arXiv:2612.03385`)
     - `Gaia DR4 5622490972222910080` (`TIC 190943559`, `G = 12.50`, `P = 6.3265 d`, `1.47 R_Jup`, `41.0 sigma`, `FPP_95 = 5.2e-4`, 6.1-yr baseline, hot `7654 K` A/F host; **downgraded to unvalidated transit candidate:** Gaia DR4 epoch RVs carry a median error of `21 km/s` per epoch and give no constraint, `K = 2.4 +/- 5.9 km/s`, so a stellar companion is not excluded)
     - `Gaia DR4 2925716127016976000` (`TIC 78685651`, `G = 13.42`, `P = 9.6933 d`, `1.58 R_Jup`, `18.8 sigma`, `FPP_95 < 1e-4`, `0.6"` WCS centroid, 6.1-yr baseline, `8011 K` pulsating `delta Scuti` A-star host; **downgraded to unvalidated transit candidate:** Gaia DR4 epoch RVs carry a median error of `40 km/s` per epoch and give no constraint, `K = 22.7 +/- 17.6 km/s`, so a stellar companion is not excluded)
     - `Gaia DR4 5391265502266355328` (`TIC 146812393`, `G = 13.50`, `P = 9.7040 d`, `1.81 R_Jup`, `71.7 sigma`, `FPP_95 = 3.2e-5`, 7.0-yr baseline, fast `P_rot = 3.91 d` G-star with an outer `gaiadr4.nss_acceleration_astro` perturber; **withdrawn, not a planet:** Gaia DR4 epoch RVs give `K = 10.3 +/- 2.5 km/s` at the transit period from `51` valid epochs, `3 deg` from the phase the transit ephemeris predicts, which implies a companion of about `0.11 M_sun` (`118 M_Jup`); the earlier "quiet `RV_err = 1.31 km/s`" statement misread `radial_velocity_error`)

## Correction: epoch radial-velocity test (9 December 2026)

The original release described `TIC 146812393` and `TIC 48068132` as velocity-quiet on the basis of the Gaia DR4 catalogue column `radial_velocity_error`. That column is the uncertainty of the combined radial velocity. It shrinks with the number of transits and is not a measure of velocity variability. The individual Gaia DR4 RVS measurements (`RvsEpochParametersSingle`) are the correct test, and Binnenfeld et al. 2026 (`arXiv:2612.03385`) had already used them to exclude `Gaia DR4 5391265502266355328` (their Table 3).

For each of the four candidates we took every epoch with `rv_validity_flag` true, converted the observation time to BJD, and fitted a circular orbit with the period and transit epoch fixed to the TESS values. Errors on `K` are scaled so that the reduced chi-square of the fit is one. A transiting companion predicts a velocity curve that crosses the systemic velocity at transit, so the phase offset is an independent check.

| Candidate | Valid epochs | Median error per epoch | `K` at the transit period | Phase offset | Companion mass | Status |
| --- | --- | --- | --- | --- | --- | --- |
| `TIC 146812393` | `51` of `71` | `7.7 km/s` | `10.3 +/- 2.5 km/s` | `-3 deg` | about `118 M_Jup` | Withdrawn: low-mass stellar companion |
| `TIC 190943559` | `39` of `39` | `21.4 km/s` | `2.4 +/- 5.9 km/s` | not significant | stellar masses not excluded | Unvalidated transit candidate, no velocity constraint |
| `TIC 48068132` | `39` of `39` | `3.0 km/s` | `0.5 +/- 0.7 km/s` | not significant | below `18 M_Jup` (3 sigma) | Giant-planet candidate, stellar companion excluded |
| `TIC 78685651` | `60` of `82` | `39.5 km/s` | `22.7 +/- 17.6 km/s` | not significant | stellar masses not excluded | Unvalidated transit candidate, no velocity constraint |

For `TIC 146812393` the semi-amplitude is detected at `4.1 sigma`, a permutation test at the fixed period gives `p = 0.0016`, and the velocity curve lies `3 deg` from the phase predicted by the transit ephemeris. Gaia's own summary table `gaiadr4.all_source_rvs` agrees: `rv_std_dev_robust = 16.6 km/s` against `rv_mean_of_errors = 10.0 km/s`, with `rv_chisq_pvalue = 0`. The system is an eclipsing binary with a low-mass stellar secondary.

For `TIC 190943559` and `TIC 78685651` the hosts are hot stars with few usable lines in the RVS window. Their epoch velocities are too noisy to detect or exclude a stellar companion, so the false-positive probabilities quoted above rest on photometry alone and the word "validated" does not apply.

![Gaia DR4 epoch radial velocities of the four candidates folded at the TESS transit period](figures/fig3_epoch_rv_folds.png)

Files added with this correction: `data/as009_epoch_rv_fold_summary.csv` (one row per candidate), `data/as009_epoch_rv_measurements.csv` (every valid epoch used), and `figures/fig3_epoch_rv_folds.png`. The verifier now refits the orbits from the measurement table. The original Bayesian validation tables are kept unchanged as the record of the first release, and the first archived Zenodo record (1.0.0) and the `v1.0.0` zip predate this correction.

## Quick Verification (Zero External Dependencies)

```bash
python verify_dr4_tess_transit_bundle.py
```

## Further catalogue entries (9 December 2026)

A wider catalogue check run on 9 December 2026 found existing entries for the objects below that the text of this study does not mention. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `2925716127016976000` | TIC 78685651 b (cand.) | Gaia DR3 2925716127016976000 | AAVSO VSX | VAR; period 0.086761 d | 0.04 |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 4 objects of this study are affected: for **4** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `2925716127016976000` | TIC 78685651 b (cand.) | Unchanged: Under Review (No Velocity Constraint) | Downgraded on 9 December 2026 to an unvalidated transit candidate. The Gaia DR4 epoch radial velocities (median error 40 km/s per epoch) can neither detect nor exclude a stellar companion, so the validation rests on photometry alone. Catalogued in SIMBAD as Gaia DR3 2925716127016976000 (star, 1 reference). Listed in AAVSO VSX as a variable with a 0.087-day period; Gaia DR4 epoch velocities (median error 40 km/s) can neither detect nor exclude a stellar companion. Gaia measured the velocity 75 times with scatter 89.9 km/s against errors of 49.0 km/s (p = 0), passing the variability limit of p below 0.001 and scatter ratio above 1.3, so the host is velocity variable. The Gaia G depth is 1.91 +- 0.11 times the TESS depth, off by more than 25 percent and 3 sigma, which a planet should not show. |
| `4188862366637869056` | TIC 48068132 b (cand.) | Unchanged: Known Object (Independent Recovery) | This transit candidate and its 2.0-day period were published by Binnenfeld et al. (2026, arXiv:2612.03385); this study adds a false-positive analysis and a radial-velocity mass limit. This star is in the Mueller-Horn et al. (2026, A&A 709, A62) catalogue of Gaia DR3 dormant compact-object binary candidates (main-sequence sample), which infers a companion of 0.36 (+0.20, -0.13) solar masses from the Gaia DR3 velocity scatter. This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |
| `5391265502266355328` | TIC 146812393 b (cand.) | Unchanged: Withdrawn (Stellar Companion) | Withdrawn on 9 December 2026. Gaia DR4 epoch radial velocities show a semi-amplitude of 10.3 +/- 2.5 km/s at the transit period, in phase with the transits. The companion is a low-mass star of about 0.11 solar masses, not a planet. The source is listed as excluded in Binnenfeld et al. 2026 (arXiv:2612.03385), whose authors reported the problem. Binnenfeld et al. (2026, arXiv:2612.03385) exclude this source as a planet candidate on Gaia radial velocities, and our epoch fit gives K = 10.3 +/- 2.5 km/s in phase with the transits. The radius is 20.3 Earth radii and the measured velocity wobble (4.1 sigma) implies a companion of about 118 Jupiter masses, above the 80 Jupiter-mass limit for a star. Gaia measured the velocity 71 times with scatter 16.6 km/s against errors of 10.0 km/s (p = 0), passing the variability limit of p below 0.001 and scatter ratio above 1.3, so the host is velocity variable. The duration and depth imply an impact parameter of 0.98, above the grazing limit of 1 - Rp/R* = 0.86, so the transit is grazing and the planet radius cannot be measured. The odd and even transit depths differ by 0.1 sigma and the secondary eclipse search gives 1.7 sigma; the implied albedo of 7.01 is too bright for a planet, so this looks like an eclipsing binary. This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |
| `5622490972222910080` | TIC 190943559 b (cand.) | Unchanged: Under Review (No Velocity Constraint) | Downgraded on 9 December 2026 to an unvalidated transit candidate. The Gaia DR4 epoch radial velocities (median error 21 km/s per epoch) can neither detect nor exclude a stellar companion, so the validation rests on photometry alone. Gaia DR4 epoch velocities (median error 21 km/s) can neither detect nor exclude a stellar companion, so the candidate is unvalidated. The odd and even transit depths differ by 0.7 sigma and the secondary eclipse search gives 0.3 sigma; the implied albedo of 1.45 is too bright for a planet, so this looks like an eclipsing binary. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged.

Machine-readable copy: `data/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `5622490972222910080` | TIC 190943559 b (cand.) | Under Review (No Velocity Constraint) | Myung (2026, Zenodo doi:10.5281/zenodo.24842222, 4 December 2026) listed this star as a transiting giant-planet candidate before this study was released. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST); the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the All-Sky Automated Survey for Supernovae; the Multiple Star Catalog (Tokovinin). Earlier designations and papers for individual objects are credited in the tables and notes above.
