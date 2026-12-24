"""Peer-benchmark tests: repository background values vs published observational constraints.

Loads ``data/peer_benchmarks.json`` (published summary constraints from Planck 2018 VI,
Pantheon+ 2022, DESI DR1 2024 and DESI DR2 2025) and compares the nested-black-hole
repository's background values against them.

Design (strict ground truth):
* Schema, DOI format, and physical-bound checks are asserted.
* Residuals / pulls are computed and printed exactly; they are NOT asserted to be small,
  so real tensions (e.g. the H0 discrepancy with Pantheon+ & SH0ES) stay visible.
* Regression checks pin the pulls of the parameters the manuscript treats as predictions
  (Omega_k, w0, wa) and the H0 offset to Pantheon+ & SH0ES to the values computed from
  the published numbers, so silent edits to either side are caught.

Validity boundary: archival preprint / working repository; covariant perturbation theory
of the interior FLRW matching is not implemented (required before any CQG submission).
"""
import json
import os
import re
import sys

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

import expansion_rate_h0_diagnostic as expdiag  # noqa: E402
import novel_coupling_analysis as coupling  # noqa: E402
import observational_bounds_check as bounds  # noqa: E402

DATA_PATH = os.path.join(ROOT, "data", "peer_benchmarks.json")
DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")
REQUIRED_SOURCES = {"planck2018_VI", "pantheonplus_2022", "desi_dr1_2024"}
REQUIRED_IDS = {
    "planck2018_H0", "planck2018_Omega_m", "planck2018_Omega_Lambda",
    "planck2018_Omega_K_BAO", "planck2018_n_s", "planck2018_tau",
    "pantheonplus_Omega_m", "pantheonplus_H0",
    "desi_dr1_Omega_m_bao", "desi_dr1_w0_pantheonplus", "desi_dr1_wa_pantheonplus",
}


@pytest.fixture(scope="module")
def bench():
    with open(DATA_PATH, encoding="utf-8") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def by_id(bench):
    return {c["id"]: c for c in bench["constraints"]}


def model_values():
    """Background values actually used by the repository solvers."""
    omega_k = -0.0005
    return {
        "H0": expdiag.H0_KM_S_MPC,
        "Omega_m": expdiag.OMEGA_M0,
        "Omega_Lambda_flat": coupling.Omega_L0,
        "Omega_Lambda_closed": 1.0 - expdiag.OMEGA_M0 - omega_k,
        "Omega_k": omega_k,
        "w0": -0.95,
        "wa": -0.20,
    }


def pull(model, c):
    """(model - published) / sigma, using the published error on the side facing the model."""
    diff = model - c["value"]
    sigma = c["err_plus"] if diff >= 0 else c["err_minus"]
    return diff / sigma


# ---------------------------------------------------------------- schema
def test_schema(bench, by_id):
    assert bench["schema_version"]
    assert bench["data_tier"] == "summary"
    assert "covariant perturbation theory" in bench["validity_boundary"].lower()
    assert REQUIRED_SOURCES <= set(bench["sources"])
    for key, src in bench["sources"].items():
        assert DOI_RE.match(src["doi"]), f"{key}: bad DOI {src['doi']}"
        assert src["citation"]
    assert len(by_id) == len(bench["constraints"]), "duplicate constraint ids"
    assert REQUIRED_IDS <= set(by_id)
    for c in bench["constraints"]:
        for k in ("id", "source", "dataset", "model", "parameter", "value",
                  "err_plus", "err_minus", "location"):
            assert k in c, f"{c.get('id')}: missing {k}"
        assert c["source"] in bench["sources"]


def test_verified_dois(bench):
    assert bench["sources"]["planck2018_VI"]["doi"] == "10.1051/0004-6361/201833910"
    assert bench["sources"]["pantheonplus_2022"]["doi"] == "10.3847/1538-4357/ac8e04"
    assert bench["sources"]["desi_dr1_2024"]["doi"] == "10.1088/1475-7516/2025/02/021"
    assert bench["sources"]["desi_dr2_2025"]["doi"] == "10.1103/tr6y-kpc6"


def test_published_values_physical_bounds(bench):
    for c in bench["constraints"]:
        assert c["err_plus"] > 0 and c["err_minus"] > 0, c["id"]
        p, v = c["parameter"], c["value"]
        if p == "H0":
            assert 50.0 < v < 90.0, c["id"]
        elif p in ("Omega_m", "Omega_Lambda"):
            assert 0.0 < v < 1.0, c["id"]
        elif p == "Omega_k":
            assert -0.2 < v < 0.2, c["id"]
        elif p == "n_s":
            assert 0.8 < v < 1.1, c["id"]
        elif p == "tau":
            assert 0.0 < v < 0.2, c["id"]
        elif p in ("w0", "wa"):
            assert -3.0 < v < 1.0, c["id"]


def test_flatness_consistency_of_published_rows(by_id):
    for a, b in (("planck2018_Omega_m", "planck2018_Omega_Lambda"),
                 ("pantheonplus_Omega_m", "pantheonplus_Omega_Lambda")):
        assert by_id[a]["value"] + by_id[b]["value"] == pytest.approx(1.0, abs=1e-3)


def test_repository_bounds_script_matches_published_values(by_id):
    """observational_bounds_check.py must use the published central values."""
    obc = bounds.OBSERVATIONAL_CONSTRAINTS
    k = obc["Planck + BAO (Spatial Curvature Omega_k)"]
    assert k["Observed_Val"] == by_id["planck2018_Omega_K_BAO"]["value"]
    assert k["Obs_Error"] == by_id["planck2018_Omega_K_BAO"]["err_plus"]
    w0 = obc["DESI DR1 + Pantheon+ (Dark Energy w0)"]
    assert w0["Observed_Val"] == by_id["desi_dr1_w0_pantheonplus"]["value"]
    assert w0["Obs_Error"] == by_id["desi_dr1_w0_pantheonplus"]["err_plus"]
    wa = obc["DESI DR1 + Pantheon+ (Dark Energy wa)"]
    assert wa["Observed_Val"] == by_id["desi_dr1_wa_pantheonplus"]["value"]
    # Documented: the script symmetrizes the published +0.29/-0.25 interval to +/-0.27.
    lo = by_id["desi_dr1_wa_pantheonplus"]["err_minus"]
    hi = by_id["desi_dr1_wa_pantheonplus"]["err_plus"]
    assert lo <= wa["Obs_Error"] <= hi


def test_model_defaults_match_declared_values():
    m = model_values()
    obc = bounds.OBSERVATIONAL_CONSTRAINTS
    assert obc["Planck + BAO (Spatial Curvature Omega_k)"]["Model_Val"] == m["Omega_k"]
    assert obc["DESI DR1 + Pantheon+ (Dark Energy w0)"]["Model_Val"] == m["w0"]
    assert obc["DESI DR1 + Pantheon+ (Dark Energy wa)"]["Model_Val"] == m["wa"]
    # closed interior: Omega_k must be negative
    assert m["Omega_k"] < 0.0
    assert m["Omega_m"] + m["Omega_Lambda_closed"] + m["Omega_k"] == pytest.approx(1.0, abs=1e-12)


# ------------------------------------------------ residuals (reported, not hidden)
COMPARISONS = [
    ("H0", "planck2018_H0"),
    ("H0", "pantheonplus_H0"),
    ("H0", "desi_dr1_H0_bbn_theta"),
    ("H0", "desi_dr1_H0_cmb"),
    ("H0", "desi_dr2_H0_cmb"),
    ("Omega_m", "planck2018_Omega_m"),
    ("Omega_m", "pantheonplus_Omega_m"),
    ("Omega_m", "desi_dr1_Omega_m_bao"),
    ("Omega_m", "desi_dr2_Omega_m_bao"),
    ("Omega_Lambda_flat", "planck2018_Omega_Lambda"),
    ("Omega_Lambda_closed", "planck2018_Omega_Lambda"),
    ("Omega_k", "planck2018_Omega_K_BAO"),
    ("Omega_k", "desi_dr1_Omega_K_cmb"),
    ("Omega_k", "desi_dr2_Omega_K_cmb"),
    ("w0", "desi_dr1_w0_pantheonplus"),
    ("w0", "desi_dr2_w0_pantheonplus"),
    ("wa", "desi_dr1_wa_pantheonplus"),
    ("wa", "desi_dr2_wa_pantheonplus"),
]


def test_report_residuals(by_id):
    m = model_values()
    print("\nparameter            | model     | constraint                  | published"
          "            | residual   | pull")
    for mk, cid in COMPARISONS:
        c = by_id[cid]
        p = pull(m[mk], c)
        err = f"+{c['err_plus']}/-{c['err_minus']}"
        print(f"{mk:<20} | {m[mk]:<9.5g} | {cid:<27} | {c['value']:>8} {err:<12} |"
              f" {m[mk] - c['value']:+10.5g} | {p:+.2f} sigma")
        assert p == p and abs(p) < 1e6  # finite
    print("n_s, tau: not predicted by any repository solver "
          "(no perturbation/Boltzmann calculation).")


@pytest.mark.parametrize("mk,cid,expected", [
    ("Omega_k", "planck2018_Omega_K_BAO", -0.6315789474),
    ("Omega_k", "desi_dr1_Omega_K_cmb", -1.8125),
    ("Omega_k", "desi_dr2_Omega_K_cmb", -2.5454545455),
    ("w0", "desi_dr1_w0_pantheonplus", -1.9523809524),
    ("wa", "desi_dr1_wa_pantheonplus", 1.8965517241),
    ("H0", "pantheonplus_H0", -5.6363636364),
])
def test_pull_regression(by_id, mk, cid, expected):
    """Pins exact pulls computed from the published numbers (tension recorded, not hidden)."""
    assert pull(model_values()[mk], by_id[cid]) == pytest.approx(expected, abs=1e-6)
