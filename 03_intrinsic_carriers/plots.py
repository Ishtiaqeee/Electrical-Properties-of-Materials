"""Visualisations for the intrinsic-carrier module."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec

from semiconductors import (SEMICONDUCTORS, IntrinsicResult, Semiconductor, bandgap,
                            ei_offset, intrinsic_temperature, ni)

COLORS = {
    "Si": "#2F6690", "Ge": "#E4572E", "GaAs": "#3A9D6B",
    "ink": "#22223B", "muted": "#8D99AE", "grid": "#E6E8EB", "bg": "#FBFBFA",
    "gold": "#F2A541",
}


def apply_style() -> None:
    plt.rcParams.update({
        "figure.facecolor": COLORS["bg"], "axes.facecolor": COLORS["bg"],
        "savefig.facecolor": COLORS["bg"], "axes.edgecolor": COLORS["muted"],
        "axes.labelcolor": COLORS["ink"], "text.color": COLORS["ink"],
        "xtick.color": COLORS["ink"], "ytick.color": COLORS["ink"],
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": COLORS["grid"], "grid.linewidth": 0.8,
        "axes.titlelocation": "left", "axes.titleweight": "bold",
        "axes.titlesize": 12, "axes.titlepad": 10, "font.size": 10,
        "legend.frameon": False,
    })


def _finish(fig, path, show):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=200, bbox_inches="tight")
    if show:
        plt.show()
    plt.close(fig)
    return path


def plot_survey(path, show: bool = False):
    """Eg(T), n_i(T), intrinsic level offset and 300 K validation for Si, Ge, GaAs."""
    apply_style()
    T = np.linspace(200, 700, 251)
    fig = plt.figure(figsize=(14, 9.6))
    gs = GridSpec(2, 2, hspace=0.35, wspace=0.24, figure=fig)

    ax = fig.add_subplot(gs[0, 0])
    for k, sc in SEMICONDUCTORS.items():
        ax.plot(T, [bandgap(sc, t) for t in T], color=COLORS[k], lw=2.2, label=k)
    ax.set_xlabel("Temperature T (K)"); ax.set_ylabel("Band gap E$_g$ (eV)")
    ax.set_title("Band gap narrows with temperature (Varshni)")
    ax.legend()

    ax = fig.add_subplot(gs[0, 1])
    for k, sc in SEMICONDUCTORS.items():
        ax.semilogy(1000 / T, [ni(sc, t) for t in T], color=COLORS[k], lw=2.2, label=k)
        ax.scatter(1000 / 300, sc.ni_ref, s=55, facecolor=COLORS["bg"], edgecolor=COLORS[k],
                   linewidth=1.8, zorder=4)
    ax.set_xlabel("1000 / T (K$^{-1}$)"); ax.set_ylabel("n$_i$ (cm$^{-3}$)")
    ax.set_title("Intrinsic carrier concentration (○ = textbook, 300 K)")
    ax.legend(loc="upper right")

    ax = fig.add_subplot(gs[1, 0])
    for k, sc in SEMICONDUCTORS.items():
        ax.plot(T, [ei_offset(sc, t) * 1e3 for t in T], color=COLORS[k], lw=2.2, label=k)
    ax.axhline(0, color=COLORS["muted"], lw=1, ls="--")
    ax.set_xlabel("Temperature T (K)")
    ax.set_ylabel("E$_i$ − mid-gap (meV)")
    ax.set_title("Intrinsic Fermi level vs mid-gap: (3/4) kT ln(m$_h$*/m$_e$*)")
    ax.legend()

    ax = fig.add_subplot(gs[1, 1])
    keys = list(SEMICONDUCTORS)
    x = np.arange(len(keys)); w = 0.36
    calc = [ni(SEMICONDUCTORS[k], 300) for k in keys]
    ref = [SEMICONDUCTORS[k].ni_ref for k in keys]
    ax.bar(x - w / 2, ref, w, color=COLORS["muted"], label="Textbook")
    ax.bar(x + w / 2, calc, w, color=[COLORS[k] for k in keys], label="Computed")
    for xi, c, r in zip(x, calc, ref):
        ax.text(xi + w / 2, c * 1.35, f"{c / r:.2f}×", ha="center", fontsize=10)
    ax.set_yscale("log"); ax.set_ylim(1e5, 1e15)
    ax.set_xticks(x); ax.set_xticklabels(keys, fontsize=11)
    ax.set_ylabel("n$_i$ at 300 K (cm$^{-3}$)")
    ax.set_axisbelow(True); ax.grid(axis="x", visible=False)
    ax.set_title("Validation: computed / textbook ratio")
    ax.legend(loc="upper right")

    fig.text(0.07, 0.965, "Intrinsic carriers in Si, Ge and GaAs", fontsize=16, weight="bold", va="top")
    fig.subplots_adjust(top=0.90)
    return _finish(fig, path, show)


def _draw_band_diagram(ax, res: IntrinsicResult):
    eg, off = res.eg, res.ei_offset
    top = eg / 2 + 0.35
    ax.fill_between([0, 1], eg / 2, top, color=COLORS["Si"], alpha=0.22, lw=0)
    ax.fill_between([0, 1], -top, -eg / 2, color=COLORS["Ge"], alpha=0.22, lw=0)
    ax.plot([0, 1], [eg / 2] * 2, color=COLORS["Si"], lw=2.2)
    ax.plot([0, 1], [-eg / 2] * 2, color=COLORS["Ge"], lw=2.2)
    ax.plot([0, 1], [0, 0], color=COLORS["muted"], lw=1, ls="--")
    ax.plot([0, 1], [off] * 2, color=COLORS["gold"], lw=2.2)
    ax.annotate("", xy=(0.5, eg / 2), xytext=(0.5, -eg / 2),
                arrowprops=dict(arrowstyle="<->", color=COLORS["ink"], lw=1.4))
    ax.text(0.53, 0.0 + (0.12 if off <= 0 else -0.14), f"E$_g$ = {eg:.3f} eV", fontsize=11.5, weight="bold")
    ax.text(0.02, eg / 2 + 0.04, "E$_c$", fontsize=11, color=COLORS["Si"], weight="bold")
    ax.text(0.02, -eg / 2 - 0.13, "E$_v$", fontsize=11, color=COLORS["Ge"], weight="bold")
    ax.text(0.98, off + (0.04 if off >= 0 else -0.10), "E$_i$ = E$_F$", fontsize=11,
            color=COLORS["gold"], weight="bold", ha="right")
    ax.text(0.98, -0.0 + (-0.10 if off >= 0 else 0.04), "mid-gap", fontsize=9, color=COLORS["muted"], ha="right")
    ax.set_xlim(0, 1); ax.set_ylim(-top - 0.05, top + 0.05)
    ax.set_xticks([]); ax.set_ylabel("Energy (eV, mid-gap = 0)")
    ax.grid(False); ax.spines["bottom"].set_visible(False)
    ax.set_title("Band diagram (intrinsic)")


def plot_result(sc: Semiconductor, res: IntrinsicResult, doping, path, show: bool = False):
    """Band diagram + n_i(T) curve + numerical results for one material and temperature."""
    apply_style()
    fig = plt.figure(figsize=(15, 5.6))
    gs = GridSpec(1, 3, width_ratios=[0.8, 1.15, 1.0], wspace=0.3, figure=fig)

    _draw_band_diagram(fig.add_subplot(gs[0]), res)

    ax = fig.add_subplot(gs[1])
    T = np.linspace(200, 800, 300)
    col = COLORS.get(sc.symbol, COLORS["Si"])
    ax.semilogy(T, [ni(sc, t) for t in T], color=col, lw=2.4)
    ax.scatter(res.temperature, res.ni, s=80, color=COLORS["gold"], edgecolor=COLORS["bg"],
               linewidth=1.5, zorder=5)
    ax.annotate(f"{res.ni:.2e} cm$^{{-3}}$", (res.temperature, res.ni), xytext=(10, -18),
                textcoords="offset points", fontsize=10)
    if doping:
        try:
            ti = intrinsic_temperature(sc, doping)
            ax.axhline(doping, color=COLORS["muted"], ls="--", lw=1.2)
            ax.scatter(ti, doping, s=80, color=COLORS["ink"], zorder=5)
            ax.annotate(f"N = {doping:.0e} cm$^{{-3}}$ → T$_i$ = {ti:.0f} K", (ti, doping),
                        xytext=(-10, 14), textcoords="offset points", ha="right", fontsize=10)
        except ValueError:
            pass
    ax.set_xlabel("Temperature T (K)"); ax.set_ylabel("n$_i$ (cm$^{-3}$)")
    ax.set_title(f"n$_i$(T) for {sc.name}")

    ax = fig.add_subplot(gs[2])
    ax.set_axis_off(); ax.set_title("Results")
    rows = [
        ("Temperature", f"{res.temperature:.0f} K   (kT = {8.617333262e-5 * res.temperature * 1e3:.2f} meV)"),
        ("Band gap, E$_g$", f"{res.eg:.4f} eV"),
        ("N$_c$ | N$_v$", f"{res.nc:.2e} | {res.nv:.2e} cm$^{{-3}}$"),
        ("Intrinsic concentration, n$_i$", f"{res.ni:.3e} cm$^{{-3}}$"),
        ("E$_i$ − mid-gap", f"{res.ei_offset * 1e3:+.1f} meV"),
    ]
    y = 0.93
    for lab, val in rows:
        ax.text(0.0, y, lab, transform=ax.transAxes, color=COLORS["muted"], fontsize=9.5)
        ax.text(0.0, y - 0.06, val, transform=ax.transAxes, fontsize=12, weight="bold")
        y -= 0.15

    fig.text(0.02, 0.98, f"{sc.name}: intrinsic carrier analysis", fontsize=16, weight="bold", va="top")
    fig.text(0.02, 0.925,
             f"Model: Varshni E$_g$(T), constant DOS masses (m$_e$* = {sc.m_e} m$_0$, m$_h$* = {sc.m_h} m$_0$)",
             fontsize=10.5, color=COLORS["muted"], va="top")
    fig.subplots_adjust(top=0.80, bottom=0.1)
    return _finish(fig, path, show)
