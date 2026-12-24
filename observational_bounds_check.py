"""
=============================================================================
Observational Parameter Bounds Consistency Check
=============================================================================
Compares the Nested Black Hole Cosmology representative parameters (Table 2:
spatial curvature Omega_k = -0.0005 and phenomenological CPL dark energy
parameters w0 = -0.95, wa = -0.20) directly against the published 1D
marginalized constraints stored in data/peer_benchmarks.json (Planck 2018 + BAO,
DESI DR1 + CMB + Pantheon+, and DESI DR2 + CMB + Pantheon+).

Uses exact asymmetric 68% error bars (err_plus when model >= obs, err_minus
when model < obs). For full frequentist and Bayesian model comparison
(Delta chi^2, AIC, BIC, exact and Laplace ln B_10), see
bayesian_model_comparison.py.
=============================================================================
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BENCHMARKS_PATH = ROOT / "data" / "peer_benchmarks.json"

with open(BENCHMARKS_PATH, encoding="utf-8") as _fh:
    _BY_ID = {c["id"]: c for c in json.load(_fh)["constraints"]}

# Published Observational 1D Constraints (from data/peer_benchmarks.json)
# vs. Representative Model Parameters (Table 2)
OBSERVATIONAL_CONSTRAINTS = {
    "Planck + BAO (Spatial Curvature Omega_k)": {
        "Constraint_ID": "planck2018_Omega_K_BAO",
        "Observed_Val": _BY_ID["planck2018_Omega_K_BAO"]["value"],
        "Err_Plus": _BY_ID["planck2018_Omega_K_BAO"]["err_plus"],
        "Err_Minus": _BY_ID["planck2018_Omega_K_BAO"]["err_minus"],
        "Obs_Error": _BY_ID["planck2018_Omega_K_BAO"]["err_plus"],
        "Model_Val": -0.0005,
    },
    "DESI DR1 + CMB (Spatial Curvature Omega_k)": {
        "Constraint_ID": "desi_dr1_Omega_K_cmb",
        "Observed_Val": _BY_ID["desi_dr1_Omega_K_cmb"]["value"],
        "Err_Plus": _BY_ID["desi_dr1_Omega_K_cmb"]["err_plus"],
        "Err_Minus": _BY_ID["desi_dr1_Omega_K_cmb"]["err_minus"],
        "Obs_Error": _BY_ID["desi_dr1_Omega_K_cmb"]["err_plus"],
        "Model_Val": -0.0005,
    },
    "DESI DR2 + CMB (Spatial Curvature Omega_k)": {
        "Constraint_ID": "desi_dr2_Omega_K_cmb",
        "Observed_Val": _BY_ID["desi_dr2_Omega_K_cmb"]["value"],
        "Err_Plus": _BY_ID["desi_dr2_Omega_K_cmb"]["err_plus"],
        "Err_Minus": _BY_ID["desi_dr2_Omega_K_cmb"]["err_minus"],
        "Obs_Error": _BY_ID["desi_dr2_Omega_K_cmb"]["err_plus"],
        "Model_Val": -0.0005,
    },
    "DESI DR1 + Pantheon+ (Dark Energy w0)": {
        "Constraint_ID": "desi_dr1_w0_pantheonplus",
        "Observed_Val": _BY_ID["desi_dr1_w0_pantheonplus"]["value"],
        "Err_Plus": _BY_ID["desi_dr1_w0_pantheonplus"]["err_plus"],
        "Err_Minus": _BY_ID["desi_dr1_w0_pantheonplus"]["err_minus"],
        "Obs_Error": _BY_ID["desi_dr1_w0_pantheonplus"]["err_plus"],
        "Model_Val": -0.950,
    },
    "DESI DR1 + Pantheon+ (Dark Energy wa)": {
        "Constraint_ID": "desi_dr1_wa_pantheonplus",
        "Observed_Val": _BY_ID["desi_dr1_wa_pantheonplus"]["value"],
        "Err_Plus": _BY_ID["desi_dr1_wa_pantheonplus"]["err_plus"],
        "Err_Minus": _BY_ID["desi_dr1_wa_pantheonplus"]["err_minus"],
        "Obs_Error": _BY_ID["desi_dr1_wa_pantheonplus"]["err_plus"],
        "Model_Val": -0.20,
    },
    "DESI DR2 + Pantheon+ (Dark Energy w0)": {
        "Constraint_ID": "desi_dr2_w0_pantheonplus",
        "Observed_Val": _BY_ID["desi_dr2_w0_pantheonplus"]["value"],
        "Err_Plus": _BY_ID["desi_dr2_w0_pantheonplus"]["err_plus"],
        "Err_Minus": _BY_ID["desi_dr2_w0_pantheonplus"]["err_minus"],
        "Obs_Error": _BY_ID["desi_dr2_w0_pantheonplus"]["err_plus"],
        "Model_Val": -0.950,
    },
    "DESI DR2 + Pantheon+ (Dark Energy wa)": {
        "Constraint_ID": "desi_dr2_wa_pantheonplus",
        "Observed_Val": _BY_ID["desi_dr2_wa_pantheonplus"]["value"],
        "Err_Plus": _BY_ID["desi_dr2_wa_pantheonplus"]["err_plus"],
        "Err_Minus": _BY_ID["desi_dr2_wa_pantheonplus"]["err_minus"],
        "Obs_Error": _BY_ID["desi_dr2_wa_pantheonplus"]["err_plus"],
        "Model_Val": -0.20,
    },
}


def compute_asymmetric_pull(entry):
    obs = entry["Observed_Val"]
    mod = entry["Model_Val"]
    err = entry["Err_Plus"] if mod >= obs else entry["Err_Minus"]
    return (mod - obs) / err


def run_bounds_consistency_check():
    print("=== OBSERVATIONAL PARAMETER BOUNDS CONSISTENCY CHECK ===")
    print("Source: data/peer_benchmarks.json (Planck 2018 VI, DESI DR1 2024, DESI DR2 2025)")
    print("-" * 108)
    print(f"{'Observable Constraint':<44} | {'Published (68% CL)':<20} | {'Model Val':<10} | {'Pull':<9} | {'chi^2'}")
    print("-" * 108)

    for label, entry in OBSERVATIONAL_CONSTRAINTS.items():
        obs = entry["Observed_Val"]
        ep = entry["Err_Plus"]
        em = entry["Err_Minus"]
        mod = entry["Model_Val"]
        pull = compute_asymmetric_pull(entry)
        chi2 = pull**2
        err_str = f"{obs:+.4f} +/- {ep:.4f}" if abs(ep - em) < 1e-12 else f"{obs:+.4f} +{ep:.2f}/-{em:.2f}"
        print(f"{label:<44} | {err_str:<20} | {mod:+.4f}    | {pull:+.2f}s    | {chi2:.4f}")

    # Non-overlapping DESI DR2 summary (Omega_k, w0, wa)
    dr2_keys = [
        "DESI DR2 + CMB (Spatial Curvature Omega_k)",
        "DESI DR2 + Pantheon+ (Dark Energy w0)",
        "DESI DR2 + Pantheon+ (Dark Energy wa)",
    ]
    dr2_chi2 = sum(compute_asymmetric_pull(OBSERVATIONAL_CONSTRAINTS[k]) ** 2 for k in dr2_keys)
    print("-" * 108)
    print(f"  DESI DR2 3-Constraint Summary chi^2  : {dr2_chi2:.4f} (DOF = 3; reduced = {dr2_chi2/3.0:.4f})")
    print("  Note: Omega_k = -0.0005 sits at -2.55 sigma from DESI DR2+CMB (+0.0023 +/- 0.0011).")
    print("  For full AIC/BIC and Bayesian evidence ln B_10, run bayesian_model_comparison.py.")
    print("=" * 108)


if __name__ == "__main__":
    run_bounds_consistency_check()
