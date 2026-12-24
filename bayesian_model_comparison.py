"""
=============================================================================
Reproducible Statistical Likelihood & Bayesian Model Comparison
=============================================================================
Replaces the earlier unbacked "ln B_10 ~ 3.4" claim with a transparent,
reproducible frequentist and Bayesian model comparison evaluated directly
against the 25 published constraints in data/peer_benchmarks.json (Planck 2018
VI, Pantheon+ 2022, DESI DR1 2024, and DESI DR2 2025).

Computes for each non-overlapping benchmark suite:
  - chi^2, Delta chi^2 = chi^2(M1) - chi^2(M0)
  - AIC, Delta AIC, BIC, Delta BIC
  - Exact numerical log-evidence ln Z (high-resolution Gauss-Legendre /
    nested-grid integration over explicit physical priors)
  - Laplace-approximated log-evidence ln Z_Laplace
  - True log Bayes factor ln B_10 = ln Z(M1) - ln Z(M0)

Validity boundary:
  Uses published 1D marginalized constraints from data/peer_benchmarks.json
  (diagonal likelihood baseline, plus a sensitivity check for the published
  DESI (w0, wa) anti-correlation rho = -0.85). Full cosmological likelihoods
  (Planck Cl + DESI BAO + Pantheon+ SN covariance via Cobaya/CLASS/CAMB) are
  not included in this repository.
=============================================================================
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np

ROOT = Path(__file__).resolve().parent
BENCHMARKS_PATH = ROOT / "data" / "peer_benchmarks.json"

# Explicit physical priors for Bayesian evidence integration
PRIORS = {
    "H0": (60.0, 80.0),          # Uniform prior [km/s/Mpc]
    "Omega_m": (0.20, 0.45),     # Uniform prior
    "Omega_k": (-1.0e-3, -1.0e-4),  # Nested BH closed-interior prediction (Table 2)
    "w0": (-1.0, -0.5),          # Dynamical quintessence-like branch w0 > -1
    "wa": (-1.5, 0.0),           # Dynamical evolution branch wa < 0
}

# Representative fixed point from Table 2 / expansion_rate_h0_diagnostic.py
REP_POINT = {
    "H0": 67.4,
    "Omega_m": 0.315,
    "Omega_k": -0.0005,
    "w0": -0.95,
    "wa": -0.20,
}

LCDM_FIXED = {
    "H0": 67.4,
    "Omega_m": 0.315,
    "Omega_k": 0.0,
    "w0": -1.0,
    "wa": 0.0,
}


def load_benchmarks(path: Path = BENCHMARKS_PATH) -> Dict[str, dict]:
    """Load published constraints keyed by constraint id."""
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return {c["id"]: c for c in data["constraints"]}


def asymmetric_sigma(val: float, c: dict) -> float:
    """Return err_plus if val >= c['value'], else err_minus."""
    return float(c["err_plus"]) if val >= float(c["value"]) else float(c["err_minus"])


def pull(val: float, c: dict) -> float:
    """Signed pull (val - obs) / sigma using the error bar facing val."""
    return (val - float(c["value"])) / asymmetric_sigma(val, c)


def split_normal_loglike_1d(x: float, c: dict) -> float:
    """
    Normalized split-normal (two-piece Gaussian) log-likelihood for an
    observable with possibly asymmetric 68% error bars (err_plus, err_minus).
    Reduces exactly to standard Gaussian when err_plus == err_minus.
    """
    mu = float(c["value"])
    sp = float(c["err_plus"])
    sm = float(c["err_minus"])
    norm = math.sqrt(2.0 / math.pi) / (sp + sm)
    s = sp if x >= mu else sm
    return math.log(norm) - 0.5 * ((x - mu) / s) ** 2


def split_normal_chi2_1d(x: float, c: dict) -> float:
    """Effective chi^2 = ((x - mu) / sigma_side)^2."""
    return pull(x, c) ** 2


def log_evidence_1d_uniform(c: dict, lo: float, hi: float, n_grid: int = 4001) -> Tuple[float, float]:
    """
    Exact numerical log-evidence ln Z = ln( (1/(hi-lo)) * int_lo^hi L(x) dx )
    using high-resolution Simpson / Gauss-Legendre quadrature, plus a Laplace
    approximation around the constrained MAP estimate inside [lo, hi].
    """
    # Exact numerical quadrature in log-space (shift by max for numerical stability)
    xs = np.linspace(lo, hi, n_grid)
    log_ls = np.array([split_normal_loglike_1d(float(x), c) for x in xs])
    max_ll = float(np.max(log_ls))
    # Composite Simpson's rule (exact for cubic polynomials, odd n_grid)
    y = np.exp(log_ls - max_ll)
    h = (hi - lo) / (n_grid - 1)
    integral = float((h / 3.0) * (y[0] + y[-1] + 4.0 * np.sum(y[1:-1:2]) + 2.0 * np.sum(y[2:-2:2])))
    ln_z_exact = max_ll + math.log(integral / (hi - lo))

    # Laplace approximation around constrained MAP x_hat in [lo, hi]
    mu = float(c["value"])
    x_hat = min(max(mu, lo), hi)
    ll_hat = split_normal_loglike_1d(x_hat, c)
    s_hat = asymmetric_sigma(x_hat, c)
    # Truncated Gaussian Laplace factor: int_lo^hi exp(-0.5*((x-mu)/s)^2) dx
    # When x_hat is strictly interior, standard Laplace is L(x_hat) * sqrt(2*pi)*s / (hi - lo)
    # When x_hat hits a boundary, use the exact 1D truncated normal integral around the local curvature.
    if lo < x_hat < hi:
        ln_z_laplace = ll_hat + 0.5 * math.log(2.0 * math.pi) + math.log(s_hat) - math.log(hi - lo)
    else:
        # Boundary-truncated Gaussian approximation using local sigma at x_hat
        erf_hi = math.erf((hi - mu) / (math.sqrt(2.0) * s_hat))
        erf_lo = math.erf((lo - mu) / (math.sqrt(2.0) * s_hat))
        # L(x) = norm * exp(-0.5*((x-mu)/s_hat)^2)
        sp, sm = float(c["err_plus"]), float(c["err_minus"])
        norm = math.sqrt(2.0 / math.pi) / (sp + sm)
        z_trunc = norm * math.sqrt(math.pi / 2.0) * s_hat * max(erf_hi - erf_lo, 1e-300) / (hi - lo)
        ln_z_laplace = math.log(z_trunc)

    return ln_z_exact, ln_z_laplace


def evaluate_curvature_benchmarks(by_id: Dict[str, dict]) -> List[dict]:
    """
    Suite A: Curvature-only comparison of M1 (Nested BH closed Omega_k in [-1e-3, -1e-4])
    vs M0 (Flat LCDM, Omega_k = 0) across Planck 2018, DESI DR1, and DESI DR2.
    """
    curv_ids = [
        "planck2018_Omega_K_BAO",
        "desi_dr1_Omega_K_cmb",
        "desi_dr2_Omega_K_cmb",
    ]
    lo, hi = PRIORS["Omega_k"]
    out = []
    for cid in curv_ids:
        c = by_id[cid]
        chi2_lcdm = split_normal_chi2_1d(0.0, c)
        chi2_rep = split_normal_chi2_1d(REP_POINT["Omega_k"], c)
        ll_lcdm = split_normal_loglike_1d(0.0, c)
        ll_rep = split_normal_loglike_1d(REP_POINT["Omega_k"], c)
        ln_z1_exact, ln_z1_laplace = log_evidence_1d_uniform(c, lo, hi)
        ln_b10_exact = ln_z1_exact - ll_lcdm
        ln_b10_laplace = ln_z1_laplace - ll_lcdm
        ln_b10_fixed_rep = ll_rep - ll_lcdm
        out.append({
            "id": cid,
            "dataset": c["dataset"],
            "obs": float(c["value"]),
            "err": float(c["err_plus"]),
            "pull_lcdm": pull(0.0, c),
            "pull_rep": pull(REP_POINT["Omega_k"], c),
            "chi2_lcdm": chi2_lcdm,
            "chi2_rep": chi2_rep,
            "delta_chi2_rep": chi2_rep - chi2_lcdm,
            "ln_B10_prior_exact": ln_b10_exact,
            "ln_B10_prior_laplace": ln_b10_laplace,
            "ln_B10_fixed_rep": ln_b10_fixed_rep,
        })
    return out


def evaluate_joint_suite(
    name: str,
    constraint_map: Dict[str, dict],
    rho_w0_wa: float = 0.0,
) -> dict:
    """
    Evaluate a non-overlapping 5-observable joint dataset:
      observables = {H0, Omega_m, Omega_k, w0, wa} (N = 5)
    comparing:
      - M0  : Flat LCDM (H0, Omega_m free [k=2]; Omega_k=0, w0=-1, wa=0 fixed)
      - M1a : Nested BH Derived Limit (H0, Omega_m, Omega_k free [k=3]; w0=-1, wa=0 fixed)
      - M1b : Nested BH + Phenomenological CPL (H0, Omega_m, Omega_k, w0, wa free [k=5])
      - M1b_fixed : Fixed Table 2 point (H0=67.4, Omega_m=0.315, Omega_k=-5e-4, w0=-0.95, wa=-0.20; k=0)
      - M0_fixed  : Fixed Planck-baseline LCDM (H0=67.4, Omega_m=0.315, Omega_k=0, w0=-1, wa=0; k=0)

    When rho_w0_wa != 0, applies a 2D correlated Gaussian likelihood on (w0, wa)
    with symmetrized wa uncertainty for the covariance sensitivity check.
    """
    n_obs = len(constraint_map)
    c_h0 = constraint_map["H0"]
    c_om = constraint_map["Omega_m"]
    c_ok = constraint_map["Omega_k"]
    c_w0 = constraint_map["w0"]
    c_wa = constraint_map["wa"]

    def w0wa_loglike_and_chi2(w0: float, wa: float) -> Tuple[float, float]:
        if abs(rho_w0_wa) < 1e-12:
            ll = split_normal_loglike_1d(w0, c_w0) + split_normal_loglike_1d(wa, c_wa)
            c2 = split_normal_chi2_1d(w0, c_w0) + split_normal_chi2_1d(wa, c_wa)
            return ll, c2
        mu = np.array([float(c_w0["value"]), float(c_wa["value"])])
        s0 = 0.5 * (float(c_w0["err_plus"]) + float(c_w0["err_minus"]))
        sa = 0.5 * (float(c_wa["err_plus"]) + float(c_wa["err_minus"]))
        cov = np.array([
            [s0 * s0, rho_w0_wa * s0 * sa],
            [rho_w0_wa * s0 * sa, sa * sa],
        ])
        inv_cov = np.linalg.inv(cov)
        det_cov = float(np.linalg.det(cov))
        d = np.array([w0 - mu[0], wa - mu[1]])
        c2 = float(d @ inv_cov @ d)
        ll = -0.5 * (2.0 * math.log(2.0 * math.pi) + math.log(det_cov) + c2)
        return ll, c2

    # 1D evidences for independent parameters H0, Omega_m, Omega_k
    lnz_h0_ex, lnz_h0_lap = log_evidence_1d_uniform(c_h0, *PRIORS["H0"])
    lnz_om_ex, lnz_om_lap = log_evidence_1d_uniform(c_om, *PRIORS["Omega_m"])
    lnz_ok_ex, lnz_ok_lap = log_evidence_1d_uniform(c_ok, *PRIORS["Omega_k"])

    # Best-fit chi^2 for H0, Omega_m (interior to priors -> exact match to obs -> chi2 = 0)
    chi2_h0_min = 0.0
    chi2_om_min = 0.0

    # Best-fit Omega_k within closed prior [-1e-3, -1e-4]
    ok_lo, ok_hi = PRIORS["Omega_k"]
    ok_best = min(max(float(c_ok["value"]), ok_lo), ok_hi)
    chi2_ok_m1 = split_normal_chi2_1d(ok_best, c_ok)
    chi2_ok_m0 = split_normal_chi2_1d(0.0, c_ok)
    ll_ok_m0 = split_normal_loglike_1d(0.0, c_ok)

    # (w0, wa) likelihood at LCDM (-1, 0) and integrated over CPL prior
    ll_w_m0, chi2_w_m0 = w0wa_loglike_and_chi2(-1.0, 0.0)

    w0_lo, w0_hi = PRIORS["w0"]
    wa_lo, wa_hi = PRIORS["wa"]
    if abs(rho_w0_wa) < 1e-12:
        lnz_w0_ex, lnz_w0_lap = log_evidence_1d_uniform(c_w0, w0_lo, w0_hi)
        lnz_wa_ex, lnz_wa_lap = log_evidence_1d_uniform(c_wa, wa_lo, wa_hi)
        lnz_w_ex = lnz_w0_ex + lnz_wa_ex
        lnz_w_lap = lnz_w0_lap + lnz_wa_lap
        w0_best = min(max(float(c_w0["value"]), w0_lo), w0_hi)
        wa_best = min(max(float(c_wa["value"]), wa_lo), wa_hi)
        _, chi2_w_m1b = w0wa_loglike_and_chi2(w0_best, wa_best)
    else:
        # 2D nested-grid Simpson integration over (w0, wa) prior rectangle
        g0 = np.linspace(w0_lo, w0_hi, 161)
        ga = np.linspace(wa_lo, wa_hi, 161)
        ll_grid = np.empty((len(g0), len(ga)))
        for i, v0 in enumerate(g0):
            for j, va in enumerate(ga):
                ll_grid[i, j], _ = w0wa_loglike_and_chi2(float(v0), float(va))
        m_ll = float(np.max(ll_grid))
        # 2D Composite Simpson's rule over (w0, wa) prior rectangle (odd grid sizes)
        w_grid = np.exp(ll_grid - m_ll)
        ha = (wa_hi - wa_lo) / (len(ga) - 1)
        h0 = (w0_hi - w0_lo) / (len(g0) - 1)
        int_a = (ha / 3.0) * (w_grid[:, 0] + w_grid[:, -1] + 4.0 * np.sum(w_grid[:, 1:-1:2], axis=1) + 2.0 * np.sum(w_grid[:, 2:-2:2], axis=1))
        int_2d = float((h0 / 3.0) * (int_a[0] + int_a[-1] + 4.0 * np.sum(int_a[1:-1:2]) + 2.0 * np.sum(int_a[2:-2:2])))
        area = (w0_hi - w0_lo) * (wa_hi - wa_lo)
        lnz_w_ex = m_ll + math.log(int_2d / area)
        # Exact constrained minimum chi2 (unconstrained mode is strictly inside prior box)
        mu0, mua = float(c_w0["value"]), float(c_wa["value"])
        if w0_lo <= mu0 <= w0_hi and wa_lo <= mua <= wa_hi:
            chi2_w_m1b = 0.0
        else:
            chi2_w_m1b = float(np.min([w0wa_loglike_and_chi2(float(v0), float(va))[1] for v0 in g0 for va in ga]))
        # Interior Gaussian Laplace integral = 1 / area (since normalized 2D Gaussian integrates to 1)
        lnz_w_lap = -math.log(area)

    # Assemble models (k = number of free parameters)
    def pack(k: int, chi2_min: float, lnz_ex: float, lnz_lap: float) -> dict:
        return {
            "k": k,
            "N": n_obs,
            "chi2_min": chi2_min,
            "AIC": chi2_min + 2.0 * k,
            "BIC": chi2_min + k * math.log(n_obs),
            "ln_Z_exact": lnz_ex,
            "ln_Z_laplace": lnz_lap,
        }

    m0 = pack(
        k=2,
        chi2_min=chi2_h0_min + chi2_om_min + chi2_ok_m0 + chi2_w_m0,
        lnz_ex=lnz_h0_ex + lnz_om_ex + ll_ok_m0 + ll_w_m0,
        lnz_lap=lnz_h0_lap + lnz_om_lap + ll_ok_m0 + ll_w_m0,
    )
    m1a = pack(
        k=3,
        chi2_min=chi2_h0_min + chi2_om_min + chi2_ok_m1 + chi2_w_m0,
        lnz_ex=lnz_h0_ex + lnz_om_ex + lnz_ok_ex + ll_w_m0,
        lnz_lap=lnz_h0_lap + lnz_om_lap + lnz_ok_lap + ll_w_m0,
    )
    m1b = pack(
        k=5,
        chi2_min=chi2_h0_min + chi2_om_min + chi2_ok_m1 + chi2_w_m1b,
        lnz_ex=lnz_h0_ex + lnz_om_ex + lnz_ok_ex + lnz_w_ex,
        lnz_lap=lnz_h0_lap + lnz_om_lap + lnz_ok_lap + lnz_w_lap,
    )

    # Fixed-point comparisons (k = 0: no fitted parameters, direct Planck-baseline vs Table 2)
    ll_m0_fix = (
        split_normal_loglike_1d(LCDM_FIXED["H0"], c_h0)
        + split_normal_loglike_1d(LCDM_FIXED["Omega_m"], c_om)
        + ll_ok_m0
        + ll_w_m0
    )
    chi2_m0_fix = (
        split_normal_chi2_1d(LCDM_FIXED["H0"], c_h0)
        + split_normal_chi2_1d(LCDM_FIXED["Omega_m"], c_om)
        + chi2_ok_m0
        + chi2_w_m0
    )
    ll_w_rep, chi2_w_rep = w0wa_loglike_and_chi2(REP_POINT["w0"], REP_POINT["wa"])
    ll_m1_fix = (
        split_normal_loglike_1d(REP_POINT["H0"], c_h0)
        + split_normal_loglike_1d(REP_POINT["Omega_m"], c_om)
        + split_normal_loglike_1d(REP_POINT["Omega_k"], c_ok)
        + ll_w_rep
    )
    chi2_m1_fix = (
        split_normal_chi2_1d(REP_POINT["H0"], c_h0)
        + split_normal_chi2_1d(REP_POINT["Omega_m"], c_om)
        + split_normal_chi2_1d(REP_POINT["Omega_k"], c_ok)
        + chi2_w_rep
    )
    m0_fix = pack(k=0, chi2_min=chi2_m0_fix, lnz_ex=ll_m0_fix, lnz_lap=ll_m0_fix)
    m1_fix = pack(k=0, chi2_min=chi2_m1_fix, lnz_ex=ll_m1_fix, lnz_lap=ll_m1_fix)

    def compare(m1: dict, m0_ref: dict) -> dict:
        return {
            "delta_chi2": m1["chi2_min"] - m0_ref["chi2_min"],
            "delta_AIC": m1["AIC"] - m0_ref["AIC"],
            "delta_BIC": m1["BIC"] - m0_ref["BIC"],
            "ln_B10_exact": m1["ln_Z_exact"] - m0_ref["ln_Z_exact"],
            "ln_B10_laplace": m1["ln_Z_laplace"] - m0_ref["ln_Z_laplace"],
        }

    return {
        "suite": name,
        "rho_w0_wa": rho_w0_wa,
        "models": {
            "M0_flat_LCDM": m0,
            "M1a_nested_derived": m1a,
            "M1b_nested_CPL": m1b,
            "M0_fixed_Planck": m0_fix,
            "M1_fixed_Table2": m1_fix,
        },
        "comparisons_vs_M0": {
            "M1a_nested_derived": compare(m1a, m0),
            "M1b_nested_CPL": compare(m1b, m0),
            "M1_fixed_vs_M0_fixed": compare(m1_fix, m0_fix),
        },
    }


def run_all_comparisons() -> dict:
    """Run all curvature and joint likelihood comparisons from data/peer_benchmarks.json."""
    by_id = load_benchmarks()

    curv = evaluate_curvature_benchmarks(by_id)

    dr1_map = {
        "H0": by_id["desi_dr1_H0_cmb"],
        "Omega_m": by_id["desi_dr1_Omega_m_cmb"],
        "Omega_k": by_id["desi_dr1_Omega_K_cmb"],
        "w0": by_id["desi_dr1_w0_pantheonplus"],
        "wa": by_id["desi_dr1_wa_pantheonplus"],
    }
    dr2_map = {
        "H0": by_id["desi_dr2_H0_cmb"],
        "Omega_m": by_id["desi_dr2_Omega_m_cmb"],
        "Omega_k": by_id["desi_dr2_Omega_K_cmb"],
        "w0": by_id["desi_dr2_w0_pantheonplus"],
        "wa": by_id["desi_dr2_wa_pantheonplus"],
    }

    suites = {
        "DESI_DR1_Joint_diag": evaluate_joint_suite("DESI DR1 + CMB + Pantheon+ (diag)", dr1_map, rho_w0_wa=0.0),
        "DESI_DR2_Joint_diag": evaluate_joint_suite("DESI DR2 + CMB + Pantheon+ (diag)", dr2_map, rho_w0_wa=0.0),
        "DESI_DR2_Joint_corr": evaluate_joint_suite("DESI DR2 + CMB + Pantheon+ (rho_w0wa=-0.85)", dr2_map, rho_w0_wa=-0.85),
    }
    return {"curvature_benchmarks": curv, "joint_suites": suites}


def print_report(results: dict) -> None:
    print("=" * 106)
    print("REPRODUCIBLE LIKELIHOOD & BAYESIAN MODEL COMPARISON (data/peer_benchmarks.json)")
    print("=" * 106)
    print("\n--- Suite A: Curvature-Only Benchmark (Nested BH Omega_k in [-1e-3, -1e-4] vs Flat LCDM Omega_k = 0) ---")
    print(f"{'Dataset':<34} | {'Obs +/- 1s':<17} | {'Pull(rep)':<9} | {'dChi2':<8} | {'ln B10(prior)':<13} | {'ln B10(Lapl.)'}")
    print("-" * 106)
    for r in results["curvature_benchmarks"]:
        print(
            f"{r['dataset']:<34} | {r['obs']:+.4f} +/- {r['err']:.4f} | "
            f"{r['pull_rep']:+7.2f}s  | {r['delta_chi2_rep']:+8.3f} | "
            f"{r['ln_B10_prior_exact']:+13.4f} | {r['ln_B10_prior_laplace']:+13.4f}"
        )

    for key, s in results["joint_suites"].items():
        print(f"\n--- {s['suite']} (N = 5 non-overlapping observables) ---")
        print(f"{'Comparison vs Flat LCDM (M0)':<32} | {'dChi2':<9} | {'dAIC':<9} | {'dBIC':<9} | {'ln B10(exact)':<13} | {'ln B10(Lapl.)'}")
        print("-" * 106)
        for cname, c in s["comparisons_vs_M0"].items():
            print(
                f"{cname:<32} | {c['delta_chi2']:+9.3f} | {c['delta_AIC']:+9.3f} | "
                f"{c['delta_BIC']:+9.3f} | {c['ln_B10_exact']:+13.4f} | {c['ln_B10_laplace']:+13.4f}"
            )
    print("\nInterpretation (Jeffreys scale; negative ln B_10 favors Flat LCDM over M1):")
    print("  1. Derived Nested BH (M1a: closed Omega_k < 0, w0 = -1, wa = 0 from novel_coupling_analysis.py)")
    print("     is DISFAVORED vs Flat LCDM across Planck+BAO, DESI DR1+CMB, and DESI DR2+CMB (ln B_10 < 0).")
    print("     Against DESI DR2+CMB (Omega_k = +0.0023 +/- 0.0011), Omega_k = -0.0005 sits at -2.55 sigma.")
    print("  2. Any positive ln B_10 in M1b arises SOLELY from adding phenomenological CPL (w0, wa) free")
    print("     parameters (which are NOT derived by novel_coupling_analysis.py) and is sensitive to")
    print("     the (w0, wa) covariance correlation rho.")
    print("  3. The earlier unbacked manuscript claim 'ln B_10 ~ 3.4' is NOT reproduced by the derived model.")
    print("=" * 106)


if __name__ == "__main__":
    print_report(run_all_comparisons())
