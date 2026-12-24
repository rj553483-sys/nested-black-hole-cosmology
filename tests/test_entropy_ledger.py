"""Regression tests for the Bekenstein-Hawking entropy ledger host-mass bound.

The ledger stores entropies in units of k_B, so the inversion
    M_ext = 1/2 * sqrt(S_int_kB * hbar * c / (pi * G))
must not divide by k_B a second time. The manuscript reports
M_ext ~ 5.4e13 M_sun, r_S ~ 5.20 pc, rho_horizon ~ 6.24e-9 kg/m^3 and
t_evap ~ 3.37e108 yr.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import entropy_ledger_calculator as elc  # noqa: E402


def _ledger_total():
    return sum(elc.ENTROPY_LEDGER_KB.values())


def test_ledger_total_matches_manuscript():
    assert np.isclose(_ledger_total(), 3.1e104, rtol=1e-3)


def test_host_mass_bound():
    M_ext, *_ = elc.evaluate_host_bounds(_ledger_total())
    assert 5.4e13 <= M_ext <= 5.5e13, f"M_ext = {M_ext:.4e} M_sun"


def test_schwarzschild_radius():
    _, r_S_m, r_S_pc, *_ = elc.evaluate_host_bounds(_ledger_total())
    assert 5.15 <= r_S_pc <= 5.25, f"r_S = {r_S_pc:.3f} pc"
    assert np.isclose(r_S_m, 1.61e17, rtol=1e-2)


def test_horizon_density_and_evaporation():
    _, _, _, rho_h, t_evap = elc.evaluate_host_bounds(_ledger_total())
    assert np.isclose(rho_h, 6.24e-9, rtol=1e-2)
    assert np.isclose(t_evap, 3.37e108, rtol=1e-2)


def test_not_double_counting_boltzmann_constant():
    """Guard against re-introducing the spurious /k_B factor (~2.69e11 inflation)."""
    S = _ledger_total()
    M_ext, *_ = elc.evaluate_host_bounds(S)
    M_expected_kg = 0.5 * np.sqrt(S * elc.hbar * elc.c / (np.pi * elc.G))
    assert np.isclose(M_ext, M_expected_kg / elc.M_sun, rtol=1e-12)
