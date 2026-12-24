"""Tests for reproducible likelihood & Bayesian model comparison and ground-truth remediation."""
import math
from pathlib import Path

import pytest

import bayesian_model_comparison as bmc
import cmb_lowl_deficit_model as cmb
import novel_coupling_analysis as nca
import observational_bounds_check as obc

ROOT = Path(__file__).resolve().parent.parent


def test_curvature_benchmarks_and_desi_dr2_tension():
    res = bmc.run_all_comparisons()
    curv = {r["id"]: r for r in res["curvature_benchmarks"]}

    dr2 = curv["desi_dr2_Omega_K_cmb"]
    assert dr2["pull_rep"] == pytest.approx(-2.5454545455, abs=1e-6)
    assert dr2["delta_chi2_rep"] == pytest.approx(2.107438, abs=1e-4)
    # Derived closed model is disfavored vs flat LCDM on DESI DR2 + CMB
    assert dr2["ln_B10_prior_exact"] < -0.9
    assert dr2["ln_B10_prior_exact"] == pytest.approx(dr2["ln_B10_prior_laplace"], abs=1e-3)

    # All three curvature datasets give negative ln B_10 for closed Omega_k < 0
    for cid in ("planck2018_Omega_K_BAO", "desi_dr1_Omega_K_cmb", "desi_dr2_Omega_K_cmb"):
        assert curv[cid]["ln_B10_prior_exact"] < 0.0


def test_joint_suites_exact_and_laplace_consistency():
    res = bmc.run_all_comparisons()
    for key in ("DESI_DR1_Joint_diag", "DESI_DR2_Joint_diag", "DESI_DR2_Joint_corr"):
        suite = res["joint_suites"][key]
        m1a = suite["comparisons_vs_M0"]["M1a_nested_derived"]
        m1b = suite["comparisons_vs_M0"]["M1b_nested_CPL"]
        # Derived model (w = -1, closed Omega_k) is disfavored in AIC, BIC, and Bayes factor
        assert m1a["delta_chi2"] > 0.0
        assert m1a["delta_AIC"] > 2.0
        assert m1a["delta_BIC"] > 1.5
        assert m1a["ln_B10_exact"] < 0.0
        assert m1a["ln_B10_exact"] == pytest.approx(m1a["ln_B10_laplace"], abs=1e-3)
        # Exact quadrature and Laplace agree closely for M1b too
        assert math.isfinite(m1b["ln_B10_exact"])
        assert abs(m1b["ln_B10_exact"] - m1b["ln_B10_laplace"]) < 0.15


def test_desi_dr2_correlated_cpl_reduces_evidence():
    res = bmc.run_all_comparisons()
    diag_b10 = res["joint_suites"]["DESI_DR2_Joint_diag"]["comparisons_vs_M0"]["M1b_nested_CPL"]["ln_B10_exact"]
    corr_b10 = res["joint_suites"]["DESI_DR2_Joint_corr"]["comparisons_vs_M0"]["M1b_nested_CPL"]["ln_B10_exact"]
    assert corr_b10 < diag_b10
    assert corr_b10 == pytest.approx(0.8024, abs=1e-2)


def test_novel_coupling_honest_lcdm_limit():
    for ratio in (1.0, 10.0, 100.0, 1000.0):
        kappa, q_flux, w0_eff = nca.evaluate_boundary_coupling(ratio)
        assert kappa == pytest.approx(1e-3 / ratio)
        assert q_flux > 0.0
        assert w0_eff == pytest.approx(-1.0, abs=1e-12)
    m_dot_req = nca.required_accretion_rate_msun_yr(target_delta_w0=0.05, S_ratio=1.0, kappa_0=1e-3)
    assert m_dot_req > 1e15


def test_cmb_lowl_deficit_honest_bounds():
    frac2, frac3, pred_d2, pred_d3 = cmb.evaluate_lowl_suppression(0.50, t_iso_gyr=1.0)
    assert frac2 == pytest.approx(-0.07971, abs=1e-4)
    assert frac3 == pytest.approx(-0.04960, abs=1e-4)
    assert pred_d2 == pytest.approx(935.0, abs=0.5)
    assert cmb.OBS_DEFICIT_L2 == pytest.approx(-0.77756, abs=1e-4)
    # Model maximum is less than 15% of the observed Planck deficit
    assert abs(frac2) < 0.15 * abs(cmb.OBS_DEFICIT_L2)


def test_observational_bounds_check_uses_desi_dr2_and_asymmetric_errors():
    dr2_ok = obc.OBSERVATIONAL_CONSTRAINTS["DESI DR2 + CMB (Spatial Curvature Omega_k)"]
    assert obc.compute_asymmetric_pull(dr2_ok) == pytest.approx(-2.5454545455, abs=1e-6)
    dr1_wa = obc.OBSERVATIONAL_CONSTRAINTS["DESI DR1 + Pantheon+ (Dark Energy wa)"]
    # Exact asymmetric upper error (+0.29), not symmetrized 0.27
    assert obc.compute_asymmetric_pull(dr1_wa) == pytest.approx(((-0.20) - (-0.75)) / 0.29, abs=1e-6)


def test_no_stale_citations_or_unbacked_bayes_factor_in_docs():
    for rel in (
        "README.md",
        "Nested_Black_Hole_Cosmology_CQG_Anonymized.tex",
        "01_Nested_Black_Hole_Cosmology_CQG_Anonymized.tex",
    ):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "083511" not in text, f"Stale DESI DR2 page 083511 found in {rel}"
        assert "gaztanaga2021" not in text, f"Unverified gaztanaga2021 key found in {rel}"
        assert "3.4 (Jeffreys" not in text, f"Unbacked ln B_10 ~ 3.4 claim found in {rel}"
        assert not any(ord(ch) < 32 and ch not in "\n\r\t" for ch in text), (
            f"Corrupted control characters found in {rel}"
        )
