"""
=============================================================================
CMB Low-Multipole Power Deficit & Planck Bandpower Evaluator
=============================================================================
Evaluates the phenomenological low-multipole (l=2 quadrupole, l=3 octopole)
temperature power suppression from residual host rotation (a/M) and de Sitter
shear damping exp(-6 * H_Lambda * t_iso) per Eq. (15), comparing predicted
bandpowers D_l against Planck 2018 / PR4 best-fit LCDM and observed values.

Ground-Truth Result:
  At t_iso = 1.0 Gyr, the model yields a quadrupole suppression of -0.32%
  (a/M = 0.10) to -7.97% (a/M = 0.50; Pred D2 = 935.0 uK^2) and an octopole
  suppression of -0.20% to -4.96%. Because the observed Planck quadrupole
  deficit is -77.76% (D2_obs = 226.0 uK^2 vs D2_LCDM = 1016.0 uK^2), this
  phenomenological shear-damping term reaches only ~10.2% of the observed
  quadrupole deficit and does NOT quantitatively account for it alone.
=============================================================================
"""

import numpy as np

# Physical Constants & Cosmological Parameters
Lambda = 1.1056e-52    # Cosmological constant (m^-2)
c = 2.99792458e8       # Speed of light (m/s)
H_Lambda = np.sqrt(Lambda * c**2 / 3.0)

# Planck 2018 / PR4 Reference Low-l Temperature Bandpowers D_l = l(l+1)C_l/(2*pi) [uK^2]
D2_LCDM, D2_OBS = 1016.0, 226.0   # Quadrupole (l=2): observed deficit = -77.76%
D3_LCDM, D3_OBS = 960.0,  490.0   # Octopole   (l=3): observed deficit = -48.96%

OBS_DEFICIT_L2 = (D2_OBS - D2_LCDM) / D2_LCDM
OBS_DEFICIT_L3 = (D3_OBS - D3_LCDM) / D3_LCDM

ALPHA2 = 0.45
ALPHA3 = 0.28


def compute_damping_factor(t_iso_years):
    """Calculates exponential shear isotropization damping exp(-6 * H_Lambda * t_iso)."""
    t_sec = t_iso_years * 365.25 * 86400.0
    return float(np.exp(-6.0 * H_Lambda * t_sec))


def evaluate_lowl_suppression(a_over_M, t_iso_gyr=1.0):
    """Return fractional suppression (frac2, frac3) and predicted (D2, D3) in uK^2."""
    damping = compute_damping_factor(t_iso_gyr * 1e9)
    frac2 = -ALPHA2 * (a_over_M**2) * damping
    frac3 = -ALPHA3 * (a_over_M**2) * damping
    return frac2, frac3, D2_LCDM * (1.0 + frac2), D3_LCDM * (1.0 + frac3)


def run_cmb_deficit_evaluation():
    print("=== CMB LOW-MULTIPOLE POWER DEFICIT & BANDPOWER EVALUATOR ===")
    print(f"Asymptotic de Sitter Hubble Rate (H_Lambda): {H_Lambda:.4e} s^-1")
    print(
        f"Planck Reference Quadrupole (l=2): LCDM = {D2_LCDM:.1f} uK^2 | "
        f"Observed = {D2_OBS:.1f} uK^2 (observed deficit = {OBS_DEFICIT_L2*100:+.2f}%)"
    )
    print(
        f"Planck Reference Octopole   (l=3): LCDM = {D3_LCDM:.1f} uK^2 | "
        f"Observed = {D3_OBS:.1f} uK^2 (observed deficit = {OBS_DEFICIT_L3*100:+.2f}%)"
    )
    print("-" * 102)

    a_over_M_list = [0.05, 0.10, 0.20, 0.30, 0.40, 0.50]
    t_iso_gyr = 1.0

    print(
        f"{'Host a/M':<9} | {'dC2/C2 (%)':<11} | {'Pred D2 (uK^2)':<15} | "
        f"{'dC3/C3 (%)':<11} | {'Pred D3 (uK^2)':<15} | {'Regime'}"
    )
    print("-" * 102)

    for a_M in a_over_M_list:
        frac2, frac3, pred_D2, pred_D3 = evaluate_lowl_suppression(a_M, t_iso_gyr=t_iso_gyr)
        note = "Linear perturbative" if a_M <= 0.10 else "2nd-order extrapolation"
        print(f"{a_M:9.2f} | {frac2*100:10.3f}% | {pred_D2:15.1f} | {frac3*100:10.3f}% | {pred_D3:15.1f} | {note}")

    max_f2, max_f3, _, _ = evaluate_lowl_suppression(0.50, t_iso_gyr=t_iso_gyr)
    share_l2 = (max_f2 / OBS_DEFICIT_L2) * 100.0
    print("-" * 102)
    print(
        f"  Ground-Truth Diagnostic: max model quadrupole suppression is {max_f2*100:.2f}% "
        f"(at a/M = 0.50, t_iso = {t_iso_gyr:.1f} Gyr),"
    )
    print(
        f"  which is only {share_l2:.1f}% of the observed {OBS_DEFICIT_L2*100:.2f}% Planck deficit "
        f"(nearly an order of magnitude smaller)."
    )
    print("=" * 102)


if __name__ == "__main__":
    run_cmb_deficit_evaluation()
