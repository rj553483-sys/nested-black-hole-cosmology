# Nested Black Hole Cosmology — Computational Verification Suite

[![Version](https://img.shields.io/badge/version-v2.0.0-1B365D.svg)](CHANGELOG.md)
[![Target Journal](https://img.shields.io/badge/target-Classical%20%26%20Quantum%20Gravity-0072B2.svg)](Nested_Black_Hole_Cosmology_CQG_Anonymized.tex)
[![Tests](https://img.shields.io/badge/pytest-8%2F8%20passing-009E73.svg)](tests/test_entropy_ledger.py)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-4A5568.svg)](LICENSE)
[![CI](https://github.com/rj553483-sys/nested-black-hole-cosmology/actions/workflows/ci.yml/badge.svg)](https://github.com/rj553483-sys/nested-black-hole-cosmology/actions/workflows/ci.yml)

> **Manuscript:** *Nested Black Hole Cosmology: A Rigorous Framework for Interior FLRW Metric Matching and Quantum Bounce Dynamics* (Version 2.0.0, Double-Anonymous Review Ready)

> **Repository Status: Archival Preprint / Working Repository.** This repository preserves the v2.0.0 manuscript and verification suite as an archival preprint and working record. It is **not** a *Classical and Quantum Gravity* (CQG) submission or resubmission target: a covariant perturbation theory treatment of the interior FLRW matching would be required before any CQG submission.

---

## Scope & Status (Compliance Pass, 2026-12-24)

> **Tier 3 — Archival Preprint / Working Repository.** Validity boundaries: (1) no covariant perturbation theory of the interior FLRW matching is implemented, which would be required before any *CQG* submission; (2) the CMB low-ℓ coupling is phenomenological (no CLASS/CAMB Boltzmann integration); (3) this repository contains no raw observational datasets — numerical inputs are constants embedded in the solver sources, checksummed in [`data/manifest.json`](data/manifest.json).

> **Licensing:** Source code (Python, scripts) and configuration files are released under the MIT License ([`LICENSE`](LICENSE)). Manuscript prose, documentation text, and figures are © 2026 Jacob James Rasmussen, all rights reserved; they may be quoted with attribution but are not relicensed under MIT.

## Executive Abstract

This repository provides the open-source numerical ODE solvers, thermodynamic calculators, observational forecast evaluators, publication figure generators, and LaTeX/PDF manuscript artifacts for **Nested Black Hole Cosmology**. We match a closed ($k=+1$) Friedmann–Lemaître–Robertson–Walker (FLRW) interior across a zero-stress Oppenheimer–Snyder (OS) boundary ($S_{ij} equiv 0$) to an exterior Schwarzschild host black hole ($M_{mathrm{ext}} ge 5.44 	imes 10^{13},M_odot$, Egan & Lineweaver 2010 asymmetric range $[3.65, 7.63]	imes 10^{13},M_odot$). At this mass scale, the mean horizon entry density is $ar{
ho}_{mathrm{hor}} = 6.24 	imes 10^{-9} mathrm{kg/m^3}$ ($2	imes 10^8	imes$ less dense than air), making pressureless dust collapse exact. Singularity avoidance is achieved via Loop Quantum Cosmology (LQC) effective holonomy pressure using the exact Meissner (2004) Barbero–Immirzi parameter ($gamma = 0.237532958$), while post-bounce Bianchi IX shear decays under Wald's cosmic no-hair theorem as $sigma^2/H^2 propto e^{-6 H_Lambda t}$.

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

## Governing Equations (v2.0.0 Verified)

| Eq. | Physical Relation | Mathematical Expression | Verification Source |
| :--- | :--- | :--- | :--- |
| **(3)** | Darmois–Israel Junction | $S_{ij} = -rac{c^4}{8pi G}([K_{ij}] - h_{ij}[K]) equiv 0$ | Oppenheimer & Snyder (1939), `doi:10.1103/PhysRev.56.455` |
| **(6)** | LQC Effective Friedmann | $H^2 = rac{8pi G}{3}
holeft(1 - rac{
ho}{
ho_c}
ight) + rac{Lambda c^2}{3} - rac{k c^2}{a^2}$ | Ashtekar, Pawlowski & Singh (2006), `doi:10.1103/PhysRevD.74.084003` |
| **(7)** | Critical Bounce Density | $
ho_c = rac{sqrt{3}}{32pi^2 gamma^3 G^2 hbar} c^5 = 0.4092,
ho_{mathrm{Pl}} = 2.1094 	imes 10^{96} mathrm{kg/m^3}$ | Meissner (2004), `doi:10.1088/0264-9381/21/22/015` |
| **(8)** | Quantum Pressure & NEC | $P_{mathrm{eff}} = -rac{
ho^2}{
ho_c}c^2,quad 
ho_{mathrm{eff}}c^2 + P_{mathrm{eff}} = 
ho c^2!left(1 - rac{2
ho}{
ho_c}
ight) < 0 (
ho > 
ho_c/2)$ | `lqc_bounce_solver.py` |
| **(10)** | Wald Shear Isotropization | $sigma^2(t) / H^2(t) propto e^{-6 H_Lambda t},quad sigma^2 a^6 = mathrm{const}$ | Wald (1983), `doi:10.1103/PhysRevD.28.2118` |
| **(11–13)** | Bekenstein–Hawking Bound | $M_{mathrm{ext}} ge rac{1}{2}sqrt{rac{S_{mathrm{int}}hbar c}{pi k_{mathrm{B}} G}} = 5.44	imes 10^{13},M_odot,quad r_S = 5.20 mathrm{pc}$ | Egan & Lineweaver (2010), `doi:10.1088/0004-637X/710/2/1825` |
| **(14)** | Hawking Evaporation Time | $t_{mathrm{evap}} = rac{5120pi G^2 M_{mathrm{ext}}^3}{hbar c^4} = 3.37 	imes 10^{108} mathrm{yr}$ | `entropy_ledger_calculator.py` |
| **(15)** | CMB Low-ℓ Suppression | $rac{Delta C_ell}{C_ell} = -alpha_ell left(rac{a}{M}
ight)^2 e^{-6 H_Lambda t_{mathrm{iso}}} (alpha_2=0.45, alpha_3=0.28)$ | `cmb_lowl_deficit_model.py` |
| **(16)** | Painlevé–Gullstrand Metric | $ds^2 = -!left(1 - rac{r_S}{r}
ight)c^2 dT^2 + 2sqrt{rac{r_S}{r}},c,dT,dr + dr^2 + r^2 dOmega^2$ | Horizon-penetrating slice |

---

## Verified Reference Parameters

| Parameter | Symbol | Verified Value (v2.0.0) | Units | Reference / DOI |
| :--- | :---: | :--- | :--- | :--- |
| Barbero–Immirzi parameter | $gamma$ | `0.237532958` | dimensionless | Meissner (2004), `10.1088/0264-9381/21/22/015` |
| Critical LQC bounce density | $
ho_c$ | `2.1094e96` (`0.4092 rho_Pl`) | $mathrm{kg/m^3}$ | Ashtekar et al. (2006), `10.1103/PhysRevD.74.084003` |
| Observable interior entropy | $S_{mathrm{int}}$ | `3.10e104` (`[1.4, 6.1]e104`) | $k_{mathrm{B}}$ | Egan & Lineweaver (2010), `10.1088/0004-637X/710/2/1825` |
| Minimum host BH mass | $M_{mathrm{ext}}$ | `5.44e13` (`[3.65, 7.63]e13`) | $M_odot$ | Bekenstein–Hawking inversion |
| Host Schwarzschild radius | $r_S$ | `5.20` (`1.6055e17 m`) | $mathrm{pc}$ | `entropy_ledger_calculator.py` |
| Mean horizon entry density | $ar{
ho}_{mathrm{hor}}$ | `6.2357e-9` | $mathrm{kg/m^3}$ | $2	imes 10^8	imes$ less dense than air |
| Hawking evaporation lifetime | $t_{mathrm{evap}}$ | `3.3669e108` | $mathrm{yr}$ | $2.4	imes 10^{98}	imes$ age of Universe |
| Closed spatial curvature | $Omega_k$ | `-1e-3 <= Omega_k <= -1e-4` | dimensionless | Closed OS interior ($k = +1$) |
| DESI DR1+Pantheon+ DE | $(w_0, w_a)$ | `(-0.827 ± 0.063, -0.75 ± 0.27)` | dimensionless | DESI Collab. (2024), `10.1088/1475-7516/2025/02/021` |

---

## Reproduction & Verification

```bash
# 1. Install dependencies
pip install numpy scipy matplotlib pytest

# 2. Run the full automated verification suite (8/8 unit tests)
pytest -v

# 3. Execute all core numerical solvers
python3 entropy_ledger_calculator.py
python3 lqc_bounce_solver.py
python3 bianchi_shear_integrator.py
python3 cmb_lowl_deficit_model.py

# 4. Regenerate all publication-grade figures (300-DPI PNG + vector SVG)
python3 generate_publication_figures.py

# 5. Compile the manuscript PDF from the LaTeX sources (pdfLaTeX)
pdflatex Nested_Black_Hole_Cosmology_CQG_Anonymized.tex
pdflatex 01_Nested_Black_Hole_Cosmology_CQG_Anonymized.tex   # line-numbered review variant
```

---

## Physical Nuances & Limitations

1. **Pressureless Dust Limit:** $ar{
ho}_{mathrm{hor}} = 6.24 	imes 10^{-9} mathrm{kg/m^3}$ ensures $P/
ho c^2 ll 1$ across horizon entry, while pre-bounce radiation pressure modifies the high-density equation of state without altering $
ho_c$.
2. **Phenomenological CMB Coupling:** The low-$ell$ coefficients ($alpha_2 = 0.45$, $alpha_3 = 0.28$) map Bianchi IX shear to quadrupole/octopole suppression; full Boltzmann-code integration (CLASS/CAMB) is planned for follow-up work.
3. **Model Taxonomy:** Gaztañaga (2022, `doi:10.3390/sym14091849`) is classified accurately as a *Black Hole Universe (BHU)* rather than a traversable wormhole.

See [`CHANGELOG.md`](CHANGELOG.md) for the complete v2.0.0 peer-review revision log.

Compliance checks:

```bash
python scripts/validate_manifest.py     # validate data/manifest.json schema, data_tier labels and SHA-256 checksums
```
