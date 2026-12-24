# Changelog

## Peer Benchmark Dataset Integration - 2026-12-24

- Added `data/peer_benchmarks.json`: published summary constraints (central values, 68% errors, DOIs, table/equation locations) transcribed from Planck 2018 VI (doi:10.1051/0004-6361/201833910; TT,TE,EE+lowE+lensing H0, Omega_m, Omega_Lambda, n_s, tau, plus Omega_K from Eqs. 46b-47b), Pantheon+ cosmological constraints (Brout et al. 2022, doi:10.3847/1538-4357/ac8e04), DESI DR1 BAO (doi:10.1088/1475-7516/2025/02/021) and DESI DR2 BAO (doi:10.1103/tr6y-kpc6). Summary values only; no raw data.
- Added `tests/test_peer_benchmarks.py` (13 tests): schema/DOI/physical-bound checks, consistency of `observational_bounds_check.py` with the published values, and an exact residual/pull report of the repository background values against the published constraints. Tensions are reported, not hidden (e.g. H0 = 67.4 vs Pantheon+ & SH0ES 73.6 +/- 1.1 is -5.64 sigma; Omega_k = -0.0005 vs DESI DR2 BAO+CMB 0.0023 +/- 0.0011 is -2.55 sigma).
- Updated `data/manifest.json` (new summary entry; note corrected to reflect the published-constraint file).
- Validity boundary unchanged: archival preprint / working repository; covariant perturbation theory of the interior FLRW matching is required before any CQG submission.

## Repository Metadata Polish - 2026-12-24

- Added live GitHub Actions CI badge to `README.md`.
- Added `.zenodo.json` deposition metadata (used by Zenodo for any future archived release).

## Compliance Pass — 2026-12-24 (GitHub Repository Compliance Checklist)

- Added Tier 3 Archival Preprint Scope & Status banner with validity boundaries and code vs. prose/figures licensing note.
- Added `data/manifest.json` (SHA-256 provenance of solver sources and vector figures; no raw observational data in repo) and `scripts/validate_manifest.py`.
- CI: `pytest -v` -> `python -m pytest -v`, plus manifest validation step; added `.gitignore`.


All notable changes to **Nested Black Hole Cosmology** are documented in this file.

## [v2.0.0-peer-review-fixes] - 2026-12-23

### Peer-Reviewed Manuscript & Code Fixes (CQG Double-Anonymous Review Prep)
- **Eq. (7) Critical Bounce Density (`Nested_Black_Hole_Cosmology_CQG_Anonymized.tex`, `01_Nested_Black_Hole_Cosmology_CQG_Anonymized.tex`):** Corrected denominator factor from `16\pi^2` to `32\pi^2` to match `lqc_bounce_solver.py` and Ashtekar, Pawlowski & Singh (2006, *Phys. Rev. D* 74, 084003, doi:10.1103/PhysRevD.74.084003).
- **Barbero–Immirzi Parameter (`lqc_bounce_solver.py` & manuscripts):** Updated `gamma` from `0.237538` to the exact Meissner (2004, *Class. Quantum Grav.* 21, 5245, doi:10.1088/0264-9381/21/22/015) value `0.237532958`.
- **Eq. (8) Effective Quantum Pressure (manuscripts):** Corrected `P_quantum` to `P_{\mathrm{eff}} = -(\rho^2/\rho_c) c^2`, clarifying that the Null Energy Condition sum `P_{\mathrm{eff}} + \rho_{\mathrm{eff}} c^2 = \rho c^2 (1 - 2\rho/\rho_c) < 0` for `\rho > \rho_c/2`, matching `lqc_bounce_solver.py`.
- **Eq. (10), Eq. (15), Abstract & `cmb_lowl_deficit_model.py`:** Corrected Wald cosmic no-hair shear ratio decay from `e^{-3 H_\Lambda t}` to `e^{-6 H_\Lambda t}` to match `bianchi_shear_integrator.py` and Wald (1983, *Phys. Rev. D* 28, 2118, doi:10.1103/PhysRevD.28.2118).
- **Eq. (14) Hawking Evaporation Timescale (manuscripts):** Corrected `t_evap` from `~10^{123}` yr to `3.37 \times 10^{108}` yr (98 orders of magnitude above the interior age) for `M_ext = 5.44 \times 10^{13} M_\odot`, matching `entropy_ledger_calculator.py`.
- **Eq. (16) Painlevé–Gullstrand Metric (manuscripts):** Removed stray factor of `c` from the cross term `(dr + \sqrt{2GM_{ext}/r}\,dT_{PG})^2` and restored dimensional consistency in the coordinate transformation.
- **Table 1 & Section 5.1 Entropy Ledger (manuscripts):** Added Egan & Lineweaver (2010, *ApJ* 710, 1825, doi:10.1088/0004-637X/710/2/1825) asymmetric SMBH uncertainties (`M_ext \in [3.65, 7.63] \times 10^{13} M_\odot`), separated WIMP dark matter from ISM/IGM gas, and added the `42–140 M_\odot` massive stellar/IMBH row.
- **Table 2 & Section 6.2 Spatial Curvature (manuscripts):** Corrected spatial curvature parameter sign for a closed (`k = +1`) universe from positive to negative (`-10^{-3} \le \Omega_k \le -10^{-4}`, consistent with Planck 2018 VI, *A&A* 641, A6, doi:10.1051/0004-6361/201833910).
- **Table 3 & Bibliography (manuscripts):** Corrected Gaztañaga (2022) label from "Traversable Wormhole" to "Black Hole Universe" (*Symmetry* 14(10), 1984, doi:10.3390/sym14101984).
- **Unit Tests (`tests/test_entropy_ledger.py`):** Added regression tests verifying Meissner `gamma`, `32\pi^2` critical bounce density, `P_eff` / NEC violation, and `e^{-6 H_\Lambda t}` CMB damping.
