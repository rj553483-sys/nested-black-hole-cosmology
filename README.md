# Nested Black Hole Cosmology

## Scope & Limitations

> **(a) Claim tested:** internal consistency of Oppenheimer–Snyder / Darmois–Israel interior matching for idealized pressureless dust, an LQC mini-superspace bounce, Wald shear decay, and the Bekenstein–Hawking entropy bound used for the host-mass estimate.  
> **(b) Not proven:** no covariant perturbation theory, no Boltzmann/MCMC likelihood, and no resolution of the black hole information paradox; the boundary coupling κ is phenomenological, and the CMB low-ℓ estimate is a phenomenological model.  
> **(c) Would falsify it:** a derivation showing the junction matching fails for the stated dust conditions, or observational CMB/BAO analyses that exclude the phenomenological low-ℓ and curvature ranges discussed in the manuscript.  


> **Author (Repository Metadata Only — Manuscript PDF Kept Strictly Double-Anonymous):** Jacob J. Rasmussen — Independent Researcher, Wisconsin, USA (ORCID: [0009-0009-7084-6523](https://orcid.org/0009-0009-7084-6523))
> **Supersession Notice:** Release v2.1.0 (December 24, 2026) supersedes earlier v1.0.x / Version 24 archival drafts, incorporating the exact bayesian_model_comparison.py DESI DR2+CMB evaluation (ln B_10 = -1.02), Lambda = 0 junction caveat, and slow-rotation extrapolation bounds. — Computational Verification Suite

[![Version](https://img.shields.io/badge/version-v2.1.1-1B365D.svg)](CHANGELOG.md)
[![Target Journal](https://img.shields.io/badge/status-Archival%20Preprint-0072B2.svg)](Nested_Black_Hole_Cosmology_CQG_Anonymized.tex)
[![Tests](https://img.shields.io/badge/pytest-28%2F28%20passing-009E73.svg)](tests/)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-4A5568.svg)](LICENSE)
[![CI](https://github.com/rj553483-sys/nested-black-hole-cosmology/actions/workflows/ci.yml/badge.svg)](https://github.com/rj553483-sys/nested-black-hole-cosmology/actions/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23961522.svg)](https://doi.org/10.5281/zenodo.23961522) | Concept DOI: [10.5281/zenodo.23961522](https://doi.org/10.5281/zenodo.23961522)

> **Manuscript:** *Nested Black Hole Cosmology: A Rigorous Framework for Interior FLRW Metric Matching and Quantum Bounce Dynamics* (Version 2.1.0, Archival Preprint)

> **Repository Status: Archival Preprint / Working Repository.** This repository preserves the manuscript and computational verification suite as an archival preprint and working record. It is **not** a *Classical and Quantum Gravity* (CQG) submission or resubmission target: a covariant perturbation theory treatment of the interior FLRW matching (plus full Boltzmann/MCMC likelihoods) would be required before any CQG submission.

---

## Scope & Status (Ground-Truth Remediation Pass, 2026-12-24)

> **Tier 3 — Archival Preprint / Working Repository.** Validity boundaries:
> 1. No covariant perturbation theory of the interior FLRW matching is implemented (required before any *CQG* submission).
> 2. The CMB low-$\ell$ shear-damping term (`cmb_lowl_deficit_model.py`) is phenomenological (no CLASS/CAMB Boltzmann integration) and yields a maximum quadrupole suppression of **$-7.97\%$** ($a/M = 0.50$, $t_{\mathrm{iso}} = 1.0\,\mathrm{Gyr}$; $D_2 = 935.0\,\mu\mathrm{K}^2$), which is only **$\sim 10.3\%$** of the observed Planck **$-77.76\%$** deficit ($226.0$ vs $1016.0\,\mu\mathrm{K}^2$) and falls nearly an order of magnitude short on its own.
> 3. The holographic boundary-flux script (`novel_coupling_analysis.py`) yields **$w_{0,\mathrm{eff}} = -1.000000$** ($\Delta w_0 \le 4.6 \times 10^{-15}$, the exact $\Lambda$CDM limit) at astrophysical accretion rates; the CPL values $(w_0 = -0.95, w_a = -0.20)$ in `expansion_rate_h0_diagnostic.py` are phenomenological representative inputs, not derived outputs.
> 4. Published observational constraints are stored as 25 verified summary values in [`data/peer_benchmarks.json`](data/peer_benchmarks.json) (checksummed in [`data/manifest.json`](data/manifest.json)); no raw observational catalogs or full MCMC chains are included.

> **Licensing:** Source code (Python, scripts) and configuration files are released under the MIT License ([`LICENSE`](LICENSE)). Manuscript prose, documentation text, and figures are licensed under CC BY 4.0 ([`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt)).

## Executive Abstract

This repository provides the open-source numerical ODE solvers, thermodynamic calculators, reproducible likelihood & Bayesian model comparison code (`bayesian_model_comparison.py`), publication figure generators, and LaTeX manuscript artifacts for **Nested Black Hole Cosmology**. We match a closed ($k=+1$) Friedmann–Lemaître–Robertson–Walker (FLRW) interior across a zero-stress Oppenheimer–Snyder (OS) boundary ($S_{ij} \equiv 0$) to an exterior Schwarzschild host black hole ($M_{\mathrm{ext}} \ge 5.44 \times 10^{13}\,M_\odot$, Egan & Lineweaver 2010 asymmetric range $[3.65, 7.63]\times 10^{13}\,M_\odot$). At this mass scale, the mean horizon entry density is $\bar{\rho}_{\mathrm{hor}} = 6.24 \times 10^{-9}\,\mathrm{kg/m^3}$ ($2\times 10^8\times$ less dense than air), making pressureless dust collapse exact. Singularity avoidance is achieved via Loop Quantum Cosmology (LQC) effective holonomy pressure using the exact Meissner (2004) Barbero–Immirzi parameter ($\gamma = 0.237532958$), while post-bounce Bianchi IX shear decays under Wald's cosmic no-hair theorem as $\sigma^2/H^2 \propto e^{-6 H_\Lambda t}$.

---

## Reproducible Likelihood & Bayesian Model Comparison (`bayesian_model_comparison.py`)

All observational comparisons are computed directly from the 25 published Planck 2018 VI, Pantheon+ 2022, DESI DR1 2024, and DESI DR2 2025 constraints in `data/peer_benchmarks.json` using exact numerical quadrature and Laplace approximations (replacing the earlier unbacked `ln B_10 ~ 3.4` manuscript claim):

| Benchmark Suite | Model Comparison vs Flat $\Lambda$CDM ($M_0$) | Representative Pull | $\Delta\chi^2$ | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ | $\ln B_{10}$ (exact) | Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Planck 2018 + lensing + BAO ($\Omega_k = +0.0007 \pm 0.0019$) | $M_{1a}$: Closed $\Omega_k \in [-10^{-3}, -10^{-4}]$ | $-0.63\sigma$ | $+0.263$ (rep.) | — | — | $-0.1538$ | Inconclusive (slight $\Lambda$CDM edge) |
| DESI DR1 + CMB ($\Omega_k = +0.0024 \pm 0.0016$) | $M_{1a}$: Derived Nested BH ($w=-1$) | $-1.81\sigma$ | $+0.191$ (min) / $+1.035$ (rep.) | $+2.191$ | $+1.801$ | $-0.5439$ | Disfavored vs Flat $\Lambda$CDM |
| DESI DR2 + CMB ($\Omega_k = +0.0023 \pm 0.0011$) | $M_{1a}$: Derived Nested BH ($w=-1$) | **$-2.55\sigma$** | $+0.388$ (min) / $+2.107$ (rep.) | $+2.388$ | $+1.998$ | **$-1.0211$** | **Disfavored vs Flat $\Lambda$CDM** |
| DESI DR2 + CMB + Pantheon+ ($\rho_{w_0 w_a} = -0.85$) | $M_{1b}$: + Phenomenological CPL $(w_0, w_a)$ | $-2.55\sigma$ ($\Omega_k$) | $-9.265$ | $-3.265$ | $-4.436$ | $+0.8024$ | Weak; driven solely by un-derived CPL |

---

## Publication Figures (Generated Directly from Verified Solvers)

### Figure 1 — Empirical Cosmic Entropy Ledger & Host Black Hole Mass Bounds
![Figure 1: Entropy Ledger and Host Mass Bounds](figures/fig1_entropy_ledger_host_bounds.svg)

### Figure 2 — Non-Singular LQC Quantum Bounce Trajectory & NEC Violation Window
![Figure 2: LQC Quantum Bounce](figures/fig2_lqc_quantum_bounce.svg)

### Figure 3 — Bianchi IX Shear Isotropization (Wald 1983) & CMB Low-ℓ Power Deficit
![Figure 3: Bianchi Shear and CMB Deficit](figures/fig3_bianchi_shear_cmb_deficit.svg)

### Figure 4 — Closed FLRW / DESI DR1+Pantheon+ Parameter Space & Hawking Stability
![Figure 4: Curvature, DESI, and Hawking Stability](figures/fig4_curvature_desi_hawking_stability.svg)

---

## Governing Equations (v2.1.0 Verified)

| Eq. | Physical Relation | Mathematical Expression | Verification Source |
| :--- | :--- | :--- | :--- |
| **(3)** | Darmois–Israel Junction | $S_{ij} = -\frac{c^4}{8\pi G}([K_{ij}] - h_{ij}[K]) \equiv 0$ | Oppenheimer & Snyder (1939), `doi:10.1103/PhysRev.56.455` |
| **(6)** | LQC Effective Friedmann | $H^2 = \frac{8\pi G}{3}\rho\left(1 - \frac{\rho}{\rho_c}\right) + \frac{\Lambda c^2}{3} - \frac{k c^2}{a^2}$ | Ashtekar, Pawlowski & Singh (2006), `doi:10.1103/PhysRevD.74.084003` |
| **(7)** | Critical Bounce Density | $\rho_c = \frac{\sqrt{3}}{32\pi^2 \gamma^3 G^2 \hbar} c^5 = 0.4092\,\rho_{\mathrm{Pl}} = 2.1094 \times 10^{96}\,\mathrm{kg/m^3}$ | Meissner (2004), `doi:10.1088/0264-9381/21/22/015` |
| **(8)** | Quantum Pressure & NEC | $P_{\mathrm{eff}} = -\frac{\rho^2}{\rho_c}c^2,\quad \rho_{\mathrm{eff}}c^2 + P_{\mathrm{eff}} = \rho c^2\left(1 - \frac{2\rho}{\rho_c}\right) < 0\ (\rho > \rho_c/2)$ | `lqc_bounce_solver.py` |
| **(10)** | Wald Shear Isotropization | $\sigma^2(t) / H^2(t) \propto e^{-6 H_\Lambda t},\quad \sigma^2 a^6 = \mathrm{const}$ | Wald (1983), `doi:10.1103/PhysRevD.28.2118` |
| **(11–13)** | Bekenstein–Hawking Bound | $M_{\mathrm{ext}} \ge \frac{1}{2}\sqrt{\frac{S_{\mathrm{int}}\hbar c}{\pi k_{\mathrm{B}} G}} = 5.44\times 10^{13}\,M_\odot,\quad r_S = 5.20\,\mathrm{pc}$ | Egan & Lineweaver (2010), `doi:10.1088/0004-637X/710/2/1825` |
| **(14)** | Hawking Evaporation Time | $t_{\mathrm{evap}} = \frac{5120\pi G^2 M_{\mathrm{ext}}^3}{\hbar c^4} = 3.37 \times 10^{108}\,\mathrm{yr}$ | `entropy_ledger_calculator.py` |
| **(15)** | CMB Low-$\ell$ Suppression | $\frac{\Delta C_\ell}{C_\ell} = -\alpha_\ell \left(\frac{a}{M}\right)^2 e^{-6 H_\Lambda t_{\mathrm{iso}}}\ (\alpha_2=0.45,\ \alpha_3=0.28)$ | `cmb_lowl_deficit_model.py` (max $-7.97\%$ vs $-77.76\%$ obs.) |
| **(16)** | Painlevé–Gullstrand Metric | $ds^2 = -\left(1 - \frac{r_S}{r}\right)c^2 dT^2 + 2\sqrt{\frac{r_S}{r}}\,c\,dT\,dr + dr^2 + r^2 d\Omega^2$ | Horizon-penetrating slice |

---

## Verified Reference Parameters

| Parameter | Symbol | Verified Value (v2.1.0) | Units | Reference / DOI |
| :--- | :---: | :--- | :--- | :--- |
| Barbero–Immirzi parameter | $\gamma$ | `0.237532958` | dimensionless | Meissner (2004), `10.1088/0264-9381/21/22/015` |
| Critical LQC bounce density | $\rho_c$ | `2.1094e96` (`0.4092 rho_Pl`) | $\mathrm{kg/m^3}$ | Ashtekar et al. (2006), `10.1103/PhysRevD.74.084003` |
| Observable interior entropy | $S_{\mathrm{int}}$ | `3.10e104` (`[1.4, 6.1]e104`) | $k_{\mathrm{B}}$ | Egan & Lineweaver (2010), `10.1088/0004-637X/710/2/1825` |
| Minimum host BH mass | $M_{\mathrm{ext}}$ | `5.44e13` (`[3.65, 7.63]e13`) | $M_\odot$ | Bekenstein–Hawking inversion |
| Host Schwarzschild radius | $r_S$ | `5.20` (`1.6055e17 m`) | $\mathrm{pc}$ | `entropy_ledger_calculator.py` |
| Mean horizon entry density | $\bar{\rho}_{\mathrm{hor}}$ | `6.2357e-9` | $\mathrm{kg/m^3}$ | $2\times 10^8\times$ less dense than air |
| Hawking evaporation lifetime | $t_{\mathrm{evap}}$ | `3.3669e108` | $\mathrm{yr}$ | $2.4\times 10^{98}\times$ age of Universe |
| Closed spatial curvature | $\Omega_k$ | `-1e-3 <= Omega_k <= -1e-4` | dimensionless | Closed OS interior ($k = +1$); $-2.55\sigma$ vs DESI DR2+CMB |
| DESI DR2 + CMB Curvature | $\Omega_k$ | `+0.0023 ± 0.0011` | dimensionless | DESI Collab. (2025), PRD 112, `083515`, `10.1103/tr6y-kpc6` |
| DESI DR2 + Pantheon+ DE | $(w_0, w_a)$ | `(-0.838 ± 0.055, -0.62 +0.22/-0.19)` | dimensionless | DESI Collab. (2025), PRD 112, `083515`, `10.1103/tr6y-kpc6` |

---

## Reproduction & Verification

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the full automated verification suite
python -m pytest -v

# 3. Execute core numerical solvers & Bayesian model comparison
python3 entropy_ledger_calculator.py
python3 lqc_bounce_solver.py
python3 bianchi_shear_integrator.py
python3 cmb_lowl_deficit_model.py
python3 novel_coupling_analysis.py
python3 observational_bounds_check.py
python3 bayesian_model_comparison.py

# 4. Validate data/manifest.json (schema + SHA-256)
python3 scripts/validate_manifest.py

# 5. Regenerate all publication-grade vector figures
python3 generate_publication_figures.py
```

---

## Physical Nuances & Limitations

1. **Pressureless Dust Limit:** $\bar{\rho}_{\mathrm{hor}} = 6.24 \times 10^{-9}\,\mathrm{kg/m^3}$ ensures $P/\rho c^2 \ll 1$ across horizon entry, while pre-bounce radiation pressure modifies the high-density equation of state without altering $\rho_c$.
2. **Phenomenological CMB Coupling:** The low-$\ell$ coefficients ($\alpha_2 = 0.45$, $\alpha_3 = 0.28$) map Bianchi IX shear to at most $-7.97\%$ quadrupole suppression ($t_{\mathrm{iso}} = 1\,\mathrm{Gyr}$, $a/M = 0.50$), nearly an order of magnitude smaller than the observed $-77.76\%$ Planck deficit; full Boltzmann-code integration (CLASS/CAMB) is required for perturbation spectra.
3. **Holographic Dark-Energy Limit:** `novel_coupling_analysis.py` evaluates $w_{0,\mathrm{eff}} = -1.000000$ ($\Delta w_0 \le 4.6\times 10^{-15}$) at astrophysical accretion rates; dynamical CPL parameters are phenomenological inputs, not derived outputs.
4. **Model Taxonomy:** Gaztañaga (2022, `doi:10.3390/sym14101984`) is classified accurately as a *Black Hole Universe (BHU)* rather than a traversable wormhole; Gaztañaga & Fosalba (2022, `doi:10.3390/sym14020285`, `arXiv:2104.00521`) discusses black-hole-universe boundary conditions.

See [`CHANGELOG.md`](CHANGELOG.md) for the complete revision log.
