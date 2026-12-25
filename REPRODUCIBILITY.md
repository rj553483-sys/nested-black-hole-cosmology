# Reproducibility Map — nested-black-hole-cosmology v2.1.1

Repository metadata author: Jacob J. Rasmussen — Independent Researcher, Wisconsin, USA (ORCID 0009-0009-7084-6523). The manuscript TeX and PDF are double-anonymous and contain no author, ORCID, or repository identifiers.

## Environment

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python scripts/validate_manifest.py
```

## Artifact map

| Artifact | Generator | Inputs | Command |
|---|---|---|---|
| `figures/fig1_entropy_ledger_host_bounds.svg` — Figure 1 | `generate_publication_figures.py` | `entropy_ledger_calculator.py` | `python generate_publication_figures.py` |
| `figures/fig2_lqc_quantum_bounce.svg` — Figure 2 | `generate_publication_figures.py` | `lqc_bounce_solver.py` | `python generate_publication_figures.py` |
| `figures/fig3_bianchi_shear_cmb_deficit.svg` — Figure 3 | `generate_publication_figures.py` | `bianchi_shear_integrator.py`, `cmb_lowl_deficit_model.py` | `python generate_publication_figures.py` |
| `figures/fig4_curvature_desi_hawking_stability.svg` — Figure 4 | `generate_publication_figures.py` | `observational_bounds_check.py`, `data/peer_benchmarks.json` | `python generate_publication_figures.py` |
| `docs/Nested_Black_Hole_Cosmology_CQG_v2.0.pdf` (v2.1.1 content; filename retained) | `Nested_Black_Hole_Cosmology_CQG_Anonymized.tex` | PNG exports of the four figures, named `figures/fig*_*.png` | `pdflatex Nested_Black_Hole_Cosmology_CQG_Anonymized.tex` (repeat until references settle) |

The PNG exports used for the manuscript build are not tracked; regenerate them with `python generate_publication_figures.py`, which writes both SVG and 300 dpi PNG.
