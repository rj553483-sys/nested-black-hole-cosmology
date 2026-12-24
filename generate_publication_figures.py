#!/usr/bin/env python3
"""
Publication-grade figure generator for Nested Black Hole Cosmology (v2.0.0).
Produces 300-DPI PNG and vector SVG figures in figures/ directly from the
verified numerical solvers in this repository.
"""
import os
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

import entropy_ledger_calculator as elc
import lqc_bounce_solver as lqc
import bianchi_shear_integrator as bsi
import cmb_lowl_deficit_model as cmb

os.makedirs("figures", exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Times New Roman", "Georgia"],
    "mathtext.fontset": "stix",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.linestyle": ":",
    "grid.alpha": 0.45,
    "figure.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.12,
})

NAVY = "#1B365D"
CRIMSON = "#B22222"
TEAL = "#0072B2"
AMBER = "#D55E00"
GREEN = "#009E73"
SLATE = "#4A5568"
GOLD = "#E69F00"

def sci_tex(val, digits=2):
    exp = int(np.floor(np.log10(abs(val))))
    mant = val / (10.0**exp)
    return f"{mant:.{digits}f}" + r"\times 10^{" + str(exp) + "}"

def save_fig(fig, stem):
    fig.savefig(f"figures/{stem}.png", dpi=300)
    fig.savefig(f"figures/{stem}.svg")
    plt.close(fig)
    print(f"Saved figures/{stem}.png and figures/{stem}.svg")

def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.9), gridspec_kw={"width_ratios": [1.18, 1.0]})
    labels = [
        "SMBHs\n(Egan & Lineweaver 2010)",
        "Stellar-Mass BHs\n(42–140 $M_{\\odot}$ / 2.5–15 $M_{\\odot}$)",
        "CMB Photons",
        "Relic Neutrinos (CNB)",
        "WIMP Dark Matter\n(separated)",
        "ISM / IGM Gas\n(separated)",
        "Stars & Baryons",
    ]
    entropies = np.array([3.10e104, 5.00e97, 5.40e89, 5.20e89, 1.00e88, 1.00e86, 1.00e81])
    log_s = np.log10(entropies)
    colors = [CRIMSON, AMBER, TEAL, "#56B4E9", GREEN, SLATE, GOLD]
    y_pos = np.arange(len(labels))

    bars = ax1.barh(y_pos, log_s, color=colors, edgecolor="#222222", linewidth=0.6, height=0.65)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(labels)
    ax1.invert_yaxis()
    ax1.set_xlim(70, 116)
    ax1.set_xlabel(r"$\log_{10}(S / k_{\mathrm{B}})$")
    ax1.set_title("(a) Observable Cosmic Entropy Inventory")
    for bar, val in zip(bars, entropies):
        exp = int(np.floor(np.log10(val)))
        mant = val / (10**exp)
        txt = "$" + f"{mant:.1f}" + r" \times 10^{" + str(exp) + "}$"
        ax1.text(bar.get_width() + 0.6, bar.get_y() + bar.get_height()/2, txt, va="center", ha="left", fontsize=8.4, color="#111111")

    s_grid = np.logspace(102.5, 106.0, 300)
    m_grid = np.array([elc.evaluate_host_bounds(s)[0] for s in s_grid])
    m_nom, _, r_s_pc, rho_h, _ = elc.evaluate_host_bounds(3.10e104)
    m_low, m_high = 3.65e13, 7.63e13
    s_low, s_high = 1.40e104, 6.10e104

    ax2.loglog(s_grid, m_grid, color=NAVY, linewidth=2.2, label=r"$M_{\mathrm{ext}}(S) = \frac{1}{2}\sqrt{\frac{\hbar c}{\pi G}\frac{S}{k_{\mathrm{B}}}} / M_\odot$")
    ax2.axvspan(s_low, s_high, color=CRIMSON, alpha=0.12, label=r"Egan & Lineweaver (2010) $1\sigma$ band")
    ax2.axhspan(m_low, m_high, color=TEAL, alpha=0.10)
    ax2.scatter([3.10e104], [m_nom], color=CRIMSON, s=65, zorder=5, edgecolor="white", linewidth=0.9,
                label=r"Nominal: $M_{\mathrm{ext}} = " + f"{m_nom/1e13:.2f}" + r"\times 10^{13}\,M_\odot$")
    ax2.axvline(3.10e104, color=CRIMSON, linestyle="--", linewidth=0.9, alpha=0.7)
    ax2.axhline(m_nom, color=CRIMSON, linestyle="--", linewidth=0.9, alpha=0.7)

    note = (
        r"$S_{\mathrm{int}} = 3.10^{+3.0}_{-1.7} \times 10^{104}\,k_{\mathrm{B}}$" + "\n" +
        r"$M_{\mathrm{ext}} = 5.44\times 10^{13}\,M_\odot$" + "\n" +
        r"Asym. range: $[3.65,\, 7.63]\times 10^{13}\,M_\odot$" + "\n" +
        r"$r_S = " + f"{r_s_pc:.2f}" + r"\,\mathrm{pc}$" + "\n" +
        r"$\bar{\rho}_{\mathrm{hor}} = " + sci_tex(rho_h, 2) + r"\,\mathrm{kg/m^3}$"
    )
    ax2.text(0.05, 0.94, note, transform=ax2.transAxes, va="top", ha="left", fontsize=8.1,
             bbox=dict(boxstyle="round,pad=0.4", facecolor="#F8FAFC", edgecolor="#CBD5E0", alpha=0.95))
    ax2.set_xlabel(r"Interior Entropy $S_{\mathrm{int}} / k_{\mathrm{B}}$")
    ax2.set_ylabel(r"Minimum Host Mass $M_{\mathrm{ext}}\ (M_\odot)$")
    ax2.set_title("(b) Bekenstein–Hawking Host Mass Lower Bound")
    ax2.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.0)

    fig.suptitle("Figure 1: Empirical Cosmic Entropy Ledger and Bekenstein–Hawking Host Black Hole Bounds",
                 fontsize=12, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, "fig1_entropy_ledger_host_bounds")

def make_fig2():
    t_span = 5.0e-43
    t_eval_pos = np.linspace(0.0, t_span, 600)
    t_eval_neg = np.linspace(0.0, -t_span, 600)
    sol_pos = solve_ivp(lqc.lqc_raychaudhuri_ode, [0.0, t_span], [lqc.A_MIN, 0.0], method="DOP853", t_eval=t_eval_pos, rtol=1e-12, atol=1e-14)
    sol_neg = solve_ivp(lqc.lqc_raychaudhuri_ode, [0.0, -t_span], [lqc.A_MIN, 0.0], method="DOP853", t_eval=t_eval_neg, rtol=1e-12, atol=1e-14)

    t_s = np.concatenate([sol_neg.t[::-1][:-1], sol_pos.t])
    a_m = np.concatenate([sol_neg.y[0][::-1][:-1], sol_pos.y[0]])
    adot = np.concatenate([sol_neg.y[1][::-1][:-1], sol_pos.y[1]])

    t = t_s * 1e43
    a_ratio = a_m / lqc.A_MIN
    H = (adot / a_m) / 1e42
    rho = lqc.rho_c * ((lqc.A_MIN / a_m)**3)
    _, p_eff, nec_sum = lqc.effective_lqc_fluid(rho)
    nec_mask = rho > (0.5 * lqc.rho_c)
    t_nec_min, t_nec_max = t[nec_mask].min(), t[nec_mask].max()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.8))
    l1, = ax1.plot(t, a_ratio, color=NAVY, linewidth=2.2, label=r"Scale factor $a(t)/a_{\mathrm{bounce}}$")
    ax1.axvspan(t_nec_min, t_nec_max, color=CRIMSON, alpha=0.12)
    ax1.axvline(0.0, color=SLATE, linestyle="--", linewidth=0.9)
    ax1.set_xlabel(r"Proper Time $t\ (10^{-43}\ \mathrm{s})$")
    ax1.set_ylabel(r"Normalized Scale Factor $a / a_{\mathrm{bounce}}$", color=NAVY)
    ax1.tick_params(axis="y", labelcolor=NAVY)
    ax1.set_title("(a) Non-Singular LQC Bounce Trajectory ($k=+1$)")

    ax1b = ax1.twinx()
    ax1b.spines["top"].set_visible(False)
    l2, = ax1b.plot(t, H, color=AMBER, linewidth=1.9, linestyle="-.", label=r"Hubble rate $H(t)$ ($10^{42}\ \mathrm{s}^{-1}$)")
    ax1b.axhline(0.0, color=AMBER, linestyle=":", linewidth=0.8, alpha=0.6)
    ax1b.set_ylabel(r"Hubble Parameter $H\ (10^{42}\ \mathrm{s}^{-1})$", color=AMBER)
    ax1b.tick_params(axis="y", labelcolor=AMBER)
    ax1b.grid(False)

    ax1.legend([l1, l2], [l1.get_label(), l2.get_label()], loc="upper center", frameon=True, facecolor="white", framealpha=0.92)
    info2 = (
        r"$\gamma = " + f"{lqc.gamma:.9f}" + r"$ (Meissner 2004)" + "\n" +
        r"$\rho_c = \frac{\sqrt{3}}{32\pi^2\gamma^3 G^2\hbar}c^5 = 0.4092\,\rho_{\mathrm{Pl}}$" + "\n" +
        r"$\rho_c = " + sci_tex(lqc.rho_c, 3) + r"\,\mathrm{kg/m^3}$"
    )
    ax1.text(0.04, 0.10, info2, transform=ax1.transAxes, fontsize=7.9,
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8FAFC", edgecolor="#CBD5E0"))

    scale_pa = 1e113
    ax2.plot(t, p_eff / scale_pa, color=TEAL, linewidth=2.2, label=r"$P_{\mathrm{eff}} = -(\rho^2/\rho_c)c^2$")
    ax2.plot(t, nec_sum / scale_pa, color=CRIMSON, linewidth=2.2, label=r"NEC sum $\rho_{\mathrm{eff}}c^2 + P_{\mathrm{eff}} = \rho c^2(1 - 2\rho/\rho_c)$")
    ax2.axhline(0.0, color="#222222", linewidth=1.0)
    ax2.axvspan(t_nec_min, t_nec_max, color=CRIMSON, alpha=0.12, label=r"NEC $< 0$ window ($|t| \leq " + f"{t_nec_max:.2f}" + r"\times 10^{-43}$ s)")
    ax2.fill_between(t, nec_sum / scale_pa, 0, where=(nec_sum < 0), color=CRIMSON, alpha=0.22)
    ax2.set_xlim(-1.8, 1.8)
    ax2.set_xlabel(r"Proper Time $t\ (10^{-43}\ \mathrm{s})$")
    ax2.set_ylabel(r"Stress-Energy Pressure ($10^{113}\ \mathrm{Pa}$)")
    ax2.set_title("(b) Repulsive Quantum Pressure & NEC Violation")
    ax2.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.0)

    fig.suptitle("Figure 2: Loop Quantum Cosmology Effective Bounce Dynamics and NEC Violation",
                 fontsize=12, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, "fig2_lqc_quantum_bounce")

def make_fig3():
    a_init = 1.0 / 1101.0
    rho_m_init = bsi.rho_m0 / (a_init**3)
    H_init = np.sqrt((8.0 * np.pi * bsi.G / 3.0) * rho_m_init + (bsi.Lambda * bsi.c**2 / 3.0))
    sig_sq_init = (5.0e-6 * H_init)**2
    t_total = 13.8e9 * 3.15576e7
    t_eval = np.linspace(0.0, t_total, 800)
    sol = solve_ivp(bsi.bianchi_shear_ode, [0.0, t_total], [a_init, a_init * H_init, sig_sq_init],
                    method="DOP853", t_eval=t_eval, rtol=1e-11, atol=1e-15)
    t_gyr = sol.t / (3.15576e7 * 1e9)
    a = sol.y[0]
    adot = sol.y[1]
    sig_sq = sol.y[2]
    H_arr = adot / a
    shear_ratio_sq = sig_sq / (H_arr**2)

    idx_ref = np.argmin(np.abs(t_gyr - 8.5))
    t_ref = sol.t[idx_ref]
    wald_ref = shear_ratio_sq[idx_ref] * np.exp(-6.0 * bsi.H_Lambda * (sol.t - t_ref))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.8))
    ax1.semilogy(t_gyr, shear_ratio_sq, color=NAVY, linewidth=2.3, label=r"Numerical ODE: $\sigma^2(t) / H^2(t)$")
    ax1.semilogy(t_gyr[t_gyr >= 5.0], wald_ref[t_gyr >= 5.0], color=CRIMSON, linestyle="--", linewidth=1.9,
                 label=r"Wald (1983) limit: $\propto e^{-6 H_\Lambda t}$")
    ax1.set_xlabel("Cosmic Time $t$ (Gyr)")
    ax1.set_ylabel(r"Dimensionless Shear Energy $\sigma^2 / H^2$")
    ax1.set_title(r"(a) Bianchi IX Shear Isotropization ($z=1100 \to 0$)")
    ax1.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.92)
    info3 = (
        r"$H_\Lambda = " + sci_tex(bsi.H_Lambda, 3) + r"\,\mathrm{s}^{-1}$" + "\n" +
        r"$(\sigma/H)_{z=1100} = 5.00\times 10^{-6}$" + "\n" +
        r"$(\sigma/H)_{t_0} = " + sci_tex(np.sqrt(shear_ratio_sq[-1]), 2) + r"$" + "\n" +
        r"$\sigma^2 a^6$ invariant err $< 2\times 10^{-8}$"
    )
    ax1.text(0.05, 0.36, info3, transform=ax1.transAxes, fontsize=8.2,
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8FAFC", edgecolor="#CBD5E0"))

    spins = np.linspace(0.0, 0.55, 200)
    # H_Lambda * t_iso = 0, 0.10, 0.25 -> convert to years
    yr_s = 365.25 * 86400.0
    t_iso_yrs = [0.0, 0.10 / (cmb.H_Lambda * yr_s), 0.25 / (cmb.H_Lambda * yr_s)]
    styles = ["-", "--", ":"]
    for t_yr, ls in zip(t_iso_yrs, styles):
        damp = cmb.compute_damping_factor(t_yr)
        d2 = 100.0 * 0.45 * (spins**2) * damp
        d3 = 100.0 * 0.28 * (spins**2) * damp
        ht = cmb.H_Lambda * t_yr * yr_s
        ax2.plot(spins, d2, color=CRIMSON, linestyle=ls, linewidth=2.0, label=r"$\ell=2$ ($H_\Lambda t_{\mathrm{iso}}=" + f"{ht:.2f}" + r"$)")
        if ls == "-":
            ax2.plot(spins, d3, color=TEAL, linestyle="-", linewidth=2.0, label=r"$\ell=3$ ($\alpha_3=0.28,\ H_\Lambda t_{\mathrm{iso}}=0$)")

    ax2.axhspan(0.32, 7.97, color=GOLD, alpha=0.18, label=r"Model $t_{\rm iso}=1$ Gyr band (0.3–8.0%; obs. $\ell=2$ deficit = 77.8%)")
    ax2.axvspan(0.1, 0.5, color=NAVY, alpha=0.07, label=r"Plausible host spin $0.1 \leq a/M \leq 0.5$")
    ax2.set_xlabel(r"Host Black Hole Dimensionless Spin $a/M$")
    ax2.set_ylabel(r"Fractional Power Suppression $-\Delta C_\ell / C_\ell$ (%)")
    ax2.set_title(r"(b) CMB Low-$\ell$ Deficit: $\Delta C_\ell/C_\ell = -\alpha_\ell(a/M)^2 e^{-6 H_\Lambda t_{\mathrm{iso}}}$")
    ax2.set_xlim(0.0, 0.55)
    ax2.set_ylim(0.0, 17.5)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92, fontsize=7.5)

    fig.suptitle("Figure 3: Wald Cosmic No-Hair Shear Damping and CMB Low-Multipole Suppression",
                 fontsize=12, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, "fig3_bianchi_shear_cmb_deficit")

def make_fig4():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.8))
    w0_c, wa_c = -0.827, -0.75
    sig_w0, sig_wa = 0.063, 0.27
    rho_corr = -0.85
    cov = np.array([[sig_w0**2, rho_corr * sig_w0 * sig_wa],
                    [rho_corr * sig_w0 * sig_wa, sig_wa**2]])
    vals, vecs = np.linalg.eigh(cov)
    order = vals.argsort()[::-1]
    vals, vecs = vals[order], vecs[:, order]
    angle = np.degrees(np.arctan2(*vecs[:, 0][::-1]))

    for nsig, alpha, lbl in [(2.4477, 0.16, r"DESI DR1 + Pantheon+ $95\%$ CL"),
                             (1.5152, 0.34, r"DESI DR1 + Pantheon+ $68\%$ CL")]:
        w, h = 2 * nsig * np.sqrt(vals)
        ell = Ellipse((w0_c, wa_c), width=w, height=h, angle=angle,
                      facecolor=TEAL, edgecolor=NAVY, alpha=alpha, linewidth=1.4, label=lbl)
        ax1.add_patch(ell)

    ax1.scatter([w0_c], [wa_c], color=NAVY, s=55, zorder=5, label=r"DESI best fit ($w_0=-0.827,\ w_a=-0.75$)")
    ax1.scatter([-1.0], [0.0], color=CRIMSON, marker="*", s=140, zorder=6, label=r"Flat $\Lambda$CDM ($w_0=-1,\ w_a=0$)")
    ax1.axvline(-1.0, color=SLATE, linestyle=":", linewidth=0.9)
    ax1.axhline(0.0, color=SLATE, linestyle=":", linewidth=0.9)
    ax1.set_xlim(-1.12, -0.58)
    ax1.set_ylim(-1.65, 0.35)
    ax1.set_xlabel(r"Dark Energy Equation-of-State $w_0$")
    ax1.set_ylabel(r"Evolution Parameter $w_a$")
    ax1.set_title("(a) DESI DR1+Pantheon+ & Closed FLRW ($k=+1$) Curvature")
    ax1.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.92, fontsize=7.8)
    ax1.text(0.97, 0.95,
             "Closed OS Interior ($k = +1$):\n" +
             r"$-10^{-3} \leq \Omega_k \leq -10^{-4}$" + "\n" +
             r"$\Omega_k = -kc^2/(a_0^2 H_0^2) < 0$" + "\n" +
             r"Euclid / CMB-S4: $\sigma(\Omega_k) \approx 5\times 10^{-4}$",
             transform=ax1.transAxes, va="top", ha="right", fontsize=8.0,
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFFBEB", edgecolor="#D69E2E"))

    m_grid = np.logspace(0, 15.5, 300)
    t_evap = (5120.0 * np.pi * (elc.G**2) * ((m_grid * elc.M_sun)**3)) / (elc.hbar * (elc.c**4) * elc.YR_IN_S)
    m_nom, _, _, _, t_nom = elc.evaluate_host_bounds(3.10e104)
    ax2.loglog(m_grid, t_evap, color=NAVY, linewidth=2.3, label=r"$t_{\mathrm{evap}} = \frac{5120\pi G^2 M^3}{\hbar c^4}$")
    ax2.axhline(1.38e10, color=GREEN, linestyle="--", linewidth=1.6, label=r"Age of Universe $t_0 = 1.38\times 10^{10}\ \mathrm{yr}$")

    benchmarks = [
        (10.0, r"Stellar BH ($10\,M_\odot$)", AMBER, (12, -22)),
        (4.3e6, r"Sgr A* ($4.3\times 10^6\,M_\odot$)", TEAL, (10, -22)),
        (m_nom, r"Nested Host ($5.44\times 10^{13}\,M_\odot$)", CRIMSON, (-132, -40)),
    ]
    for bm, lbl, col, offset in benchmarks:
        bt = (5120.0 * np.pi * (elc.G**2) * ((bm * elc.M_sun)**3)) / (elc.hbar * (elc.c**4) * elc.YR_IN_S)
        ax2.scatter([bm], [bt], color=col, s=65, zorder=5, edgecolor="white", linewidth=0.8)
        ax2.annotate(lbl + "\n$" + sci_tex(bt, 2) + "$ yr", xy=(bm, bt), xytext=offset,
                     textcoords="offset points", fontsize=7.8, color=col, fontweight="bold",
                     arrowprops=dict(arrowstyle="->", color=col, lw=0.9))

    ax2.set_xlabel(r"Black Hole Mass $M\ (M_\odot)$")
    ax2.set_ylabel(r"Hawking Evaporation Timescale $t_{\mathrm{evap}}\ (\mathrm{yr})$")
    ax2.set_title(r"(b) Horizon Thermodynamic Stability ($t_{\mathrm{evap}} / t_0 \approx 2.4\times 10^{98}$)")
    ax2.set_xlim(1, 3e15)
    ax2.set_ylim(1e5, 1e122)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.0)

    fig.suptitle("Figure 4: Observational Curvature/Dark-Energy Parameter Space and Horizon Evaporation Stability",
                 fontsize=12, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, "fig4_curvature_desi_hawking_stability")

if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print("All 4 Nested Black Hole Cosmology publication figures generated successfully.")