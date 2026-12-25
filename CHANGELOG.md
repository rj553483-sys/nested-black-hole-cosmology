# Changelog

## v2.1.1 — 2026-12-24 (Batch 2 checklist)

- Kept the manuscript double-anonymous. Removed "Zenodo / GitHub" and "repository diagnostics" wording from the TeX/PDF. Dialed back "emerge naturally" and information-paradox resolution claims to the idealized dust junction result and a phenomenological LQC mini-superspace discussion. Added REPRODUCIBILITY.md, LICENSE-CC-BY-4.0.txt, and a README Scope & Limitations box.


## Manuscript Referee-Point Clarifications & Duplicate Removal - 2026-12-24

- **Removed duplicate 01_Nested_Black_Hole_Cosmology_CQG_Anonymized.tex:** stale duplicate of the manuscript that still carried the retired coupling statement kappa proportional to A_ext^-1. Removed from tracking; the historical entry below that references it is retained for provenance. tests/test_bayesian_model_comparison.py no longer reads the removed file.
- **M3 (kappa defined):** Nested_Black_Hole_Cosmology_CQG_Anonymized.tex, Eq. eq:holo_flux, now defines the boundary coupling as the phenomenological parameterization kappa = kappa_0 (S_int / S_ext), kappa_0 = 10^-3 (new Eq. eq:kappa_phenom), matching novel_coupling_analysis.py and explicitly labeled as not derived from the field equations.
- **M1 (static exterior vs. Lambda > 0 interior):** added a remark in the junction-condition subsection stating that matching to a static Schwarzschild exterior is an idealized asymptotic approximation when the interior has Lambda > 0, that S_ij = 0 is established only for the classical Lambda = 0 dust case, and that a Schwarzschild-de Sitter exterior / time-dependent covariant junction treatment is deferred to future work.
- **M2 (chi_b vs. r_b):** defined the comoving boundary coordinate chi_b at first appearance and distinguished it from the areal boundary radius r_b(tau) = a(tau) sin(chi_b).
- **M4 (a/M range):** stated alongside the a/M = 0.50 evaluation that a/M > 0.10 is a second-order perturbative extrapolation beyond the strict slow-rotation regime a/M << 1, matching the regime flag in cmb_lowl_deficit_model.py.
- **Typo:** quadupolar -> quadrupolar.
- Double-anonymous manuscript front matter unchanged. No numerical results changed; manifest checksums unaffected (manuscript and tests are not manifest entries).

## Ground-Truth Remediation & Reproducible Bayesian Comparison (v2.1.0) - 2026-12-24

- **Added `bayesian_model_comparison.py`:** Replaced the unbacked `ln B_10 ~ 3.4` manuscript claim with a reproducible frequentist and Bayesian model comparison directly reading `data/peer_benchmarks.json` (computing exact `chi^2`, `Delta chi^2`, `AIC`, `BIC`, high-resolution Simpson numerical log-evidence `ln Z`, Laplace-approximated `ln Z`, and `ln B_10`, including a correlated `(w0, wa)` sensitivity check at `rho = -0.85`). Shows honestly that the physically derived closed model (`M1a`: `Omega_k in [-1e-3, -1e-4]`, `w0 = -1`, `wa = 0`) is disfavored relative to flat LCDM across Planck+BAO (`ln B_10 = -0.15`), DESI DR1+CMB (`-0.54`), and DESI DR2+CMB (`-1.02`, with `Omega_k = -0.0005` at `-2.55 sigma` from `+0.0023 +/- 0.0011`).
- **Remediated `cmb_lowl_deficit_model.py`, `generate_publication_figures.py`, manuscripts & `README.md`:** Reported exact damped quadrupole suppression (`-0.32%` to `-7.97%` at `t_iso = 1.0 Gyr`, `D2 = 935.0 uK^2`) explicitly alongside the observed Planck `-77.76%` deficit (`226.0` vs `1016.0 uK^2`), removing the overstated `5%-15%` / "quantitatively accounts for" wording and updating Figure 3.
- **Remediated `novel_coupling_analysis.py` & `expansion_rate_h0_diagnostic.py`:** Explicitly reported `w0_eff = -1.000000` (`delta_w0 <= 4.57e-15`, exact LCDM limit) and computed the required accretion rate (`M_dot = 1.09e16 M_sun/yr`) to reach `w0 = -0.95`, clarifying that CPL values `(w0 = -0.95, wa = -0.20)` are phenomenological representative inputs rather than derived outputs.
- **Remediated `observational_bounds_check.py`:** Loaded all constraints directly from `data/peer_benchmarks.json` with exact asymmetric 68% error bars and added DESI DR2 + CMB + Pantheon+ constraints.
- **Bibliography & README hygiene:** Corrected DESI DR2 page number (`083511` -> `083515`, `doi:10.1103/tr6y-kpc6`), replaced unverified `gaztanaga2021` entry with verified Gaztañaga & Fosalba (2022, *Symmetry* 14(2), 285, `doi:10.3390/sym14020285`, `arXiv:2104.00521`), fixed Gaztañaga (2022) DOI in `README.md` (`10.3390/sym14101984`), and repaired corrupted control characters in `README.md` LaTeX equations.
- **Tests & Manifest:** Added `tests/test_bayesian_model_comparison.py` and updated `data/manifest.json` (100% SHA-256 verified).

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
