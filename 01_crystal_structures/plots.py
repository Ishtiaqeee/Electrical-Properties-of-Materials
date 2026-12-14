"""Matplotlib visualisations for the crystal-structure module."""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Patch, Rectangle

from crystal import STRUCTURES, CrystalResult, analyse
from materials import MATERIALS

COLORS = {
    "BCC": "#2F6690",
    "FCC": "#E4572E",
    "corner": "#3A7CA5",
    "inner": "#F2A541",
    "ink": "#22223B",
    "muted": "#8D99AE",
    "grid": "#E6E8EB",
    "bg": "#FBFBFA",
}


def apply_style() -> None:
    """Global, minimal Matplotlib theme."""
    plt.rcParams.update({
        "figure.facecolor": COLORS["bg"],
        "axes.facecolor": COLORS["bg"],
        "savefig.facecolor": COLORS["bg"],
        "axes.edgecolor": COLORS["muted"],
        "axes.labelcolor": COLORS["ink"],
        "text.color": COLORS["ink"],
        "xtick.color": COLORS["ink"],
        "ytick.color": COLORS["ink"],
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": COLORS["grid"],
        "grid.linewidth": 0.8,
        "axes.titlelocation": "left",
        "axes.titleweight": "bold",
        "axes.titlesize": 12,
        "axes.titlepad": 10,
        "font.size": 10,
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


# --------------------------------------------------------------------------
# Panel helpers
# --------------------------------------------------------------------------
def _sphere(ax, centre, radius, color, res=48):
    u = np.linspace(0, 2 * np.pi, res)
    v = np.linspace(0, np.pi, res)
    x = centre[0] + radius * np.outer(np.cos(u), np.sin(v))
    y = centre[1] + radius * np.outer(np.sin(u), np.sin(v))
    z = centre[2] + radius * np.outer(np.ones_like(u), np.cos(v))
    ax.plot_surface(x, y, z, color=color, linewidth=0, antialiased=True, shade=True)


def _draw_unit_cell(ax, structure):
    """3-D unit cell (reduced-sphere view so atom positions stay visible)."""
    corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    if structure == "BCC":
        inner = [(0.5, 0.5, 0.5)]
    else:
        inner = [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]

    for p in corners:
        for q in corners:
            if sum(abs(i - j) for i, j in zip(p, q)) == 1 and p < q:
                ax.plot(*zip(p, q), color=COLORS["muted"], lw=1.2)
    for p in corners:
        _sphere(ax, p, 0.085, COLORS["corner"])
    for p in inner:
        _sphere(ax, p, 0.085, COLORS["inner"])

    ax.set_box_aspect((1, 1, 1))
    ax.set_xlim(-0.1, 1.1); ax.set_ylim(-0.1, 1.1); ax.set_zlim(-0.1, 1.1)
    ax.view_init(elev=20, azim=-58)
    ax.set_axis_off()

    inner_label = "body-centre atom (1 whole)" if structure == "BCC" else "face-centre atoms (½ each)"
    handles = [
        Line2D([], [], marker="o", ls="", color=COLORS["corner"], label="corner atoms (⅛ each)"),
        Line2D([], [], marker="o", ls="", color=COLORS["inner"], label=inner_label),
    ]
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.06), ncol=1, fontsize=9)


def _draw_contact(ax, structure):
    """2-D cross-section showing which atoms touch (a = 1)."""
    f = STRUCTURES[structure]["radius_factor"]
    if structure == "BCC":
        h, plane, label = math.sqrt(2), "(110) plane", r"$4R=\sqrt{3}\,a$"
        centres = [(0.5, h / 2)]
    else:
        h, plane, label = 1.0, "(100) face", r"$4R=\sqrt{2}\,a$"
        centres = [(0.5, 0.5)]
    corners = [(0, 0), (1, 0), (0, h), (1, h)]

    ax.add_patch(Rectangle((0, 0), 1, h, fill=False, ls="--", lw=1.2, ec=COLORS["muted"]))
    for x, y in corners:
        ax.add_patch(Circle((x, y), f, fc=COLORS["corner"], alpha=0.28, ec=COLORS["corner"], lw=1.5))
    for x, y in centres:
        ax.add_patch(Circle((x, y), f, fc=COLORS["inner"], alpha=0.40, ec=COLORS["inner"], lw=1.5))

    end = np.array([1.0, h])
    ax.plot([0, end[0]], [0, end[1]], color=COLORS["ink"], lw=1.8)
    ax.text(0.5, 0.02, label, transform=ax.transAxes, ha="center", va="top", fontsize=14)

    ax.set_xlim(-0.55, 1.55)
    ax.set_ylim(-0.55, h + 0.55)
    ax.set_aspect("equal")
    ax.grid(False)
    ax.set_axis_off()
    ax.set_title(f"Contact geometry · {plane}")


def _draw_results(ax, res: CrystalResult):
    ax.set_axis_off()
    ax.set_title("Results")
    rows = [
        ("Structure", res.structure),
        ("Atoms per unit cell, n", f"{res.atoms_per_cell}"),
        ("Lattice parameter, a", f"{res.lattice_parameter * 1e9:.4f} nm  ({res.lattice_parameter * 1e10:.3f} Å)"),
        ("Atomic radius, R", f"{res.atomic_radius * 1e9:.4f} nm  ({res.atomic_radius * 1e10:.3f} Å)"),
        ("Atomic concentration, C", f"{res.concentration_mm3:.3e} atoms/mm³"),
        ("Atomic packing factor", f"{res.packing_factor:.3f}"),
        ("Coordination number", f"{STRUCTURES[res.structure]['coordination']}"),
    ]
    y = 0.92
    for label, value in rows:
        ax.text(0.0, y, label, transform=ax.transAxes, color=COLORS["muted"], fontsize=9.5)
        ax.text(0.0, y - 0.055, value, transform=ax.transAxes, fontsize=12.5, weight="bold",
                color=COLORS[res.structure] if label == "Structure" else COLORS["ink"])
        y -= 0.135


# --------------------------------------------------------------------------
# Public figures
# --------------------------------------------------------------------------
def plot_result(res: CrystalResult, path, show: bool = False):
    """Unit cell + contact geometry + numerical results for one calculation."""
    apply_style()
    fig = plt.figure(figsize=(15, 5.4))
    gs = GridSpec(1, 3, width_ratios=[1.1, 0.85, 1.0], wspace=0.12, figure=fig)

    ax1 = fig.add_subplot(gs[0], projection="3d")
    _draw_unit_cell(ax1, res.structure)
    ax1.set_title(f"{res.structure} unit cell")

    ax2 = fig.add_subplot(gs[1])
    _draw_contact(ax2, res.structure)

    ax3 = fig.add_subplot(gs[2])
    _draw_results(ax3, res)

    fig.text(0.02, 0.98, f"{res.structure} crystal structure analysis", fontsize=16,
             weight="bold", va="top")
    fig.text(0.02, 0.925,
             f"Input: density = {res.density:,.0f} kg/m³   ·   molar mass = {res.molar_mass * 1e3:.3f} g/mol",
             fontsize=10.5, color=COLORS["muted"], va="top")
    fig.subplots_adjust(top=0.80, bottom=0.08)
    return _finish(fig, path, show)


def plot_survey(path, show: bool = False):
    """Compare a, C and computed-vs-tabulated radius across common metals."""
    apply_style()
    rows = []
    for m in MATERIALS:
        rows.append((m, analyse(m.structure, m.density, m.molar_mass)))
    rows.sort(key=lambda t: (t[0].structure, t[1].lattice_parameter))

    fig = plt.figure(figsize=(14, 9.6))
    gs = GridSpec(2, 2, height_ratios=[1, 1.1], hspace=0.38, wspace=0.22, figure=fig)

    # (a) lattice parameter bars --------------------------------------------
    ax = fig.add_subplot(gs[0, :])
    xs, pos, prev = [], 0, None
    for m, _ in rows:
        if prev and m.structure != prev:
            pos += 1
        xs.append(pos)
        pos += 1
        prev = m.structure
    for x, (m, r) in zip(xs, rows):
        a = r.lattice_parameter * 1e10
        ax.bar(x, a, color=COLORS[m.structure], width=0.72)
        ax.text(x, a + 0.05, f"{a:.2f}", ha="center", fontsize=9)
    ax.set_xticks(xs)
    ax.set_xticklabels([m.symbol for m, _ in rows], fontsize=11)
    ax.set_ylabel("Lattice parameter a (Å)")
    ax.set_ylim(0, 5.7)
    ax.set_axisbelow(True)
    ax.grid(axis="x", visible=False)
    ax.set_title("Lattice parameter computed from density and atomic mass")
    ax.legend(handles=[Patch(color=COLORS["BCC"], label="BCC (n = 2)"),
                       Patch(color=COLORS["FCC"], label="FCC (n = 4)")],
              loc="upper left", ncol=2)

    # (b) concentration vs density ------------------------------------------
    ax = fig.add_subplot(gs[1, 0])
    for m, r in rows:
        ax.scatter(m.density, r.concentration_mm3 / 1e19, s=70, color=COLORS[m.structure],
                   edgecolor=COLORS["bg"], linewidth=1.2, zorder=3)
        ax.annotate(m.symbol, (m.density, r.concentration_mm3 / 1e19), xytext=(-16, 5) if m.symbol == "Cr" else (5, 5),
                    textcoords="offset points", fontsize=9)
    ax.set_xlabel("Density ρ (kg/m³)")
    ax.set_ylabel("Atomic concentration C (10¹⁹ atoms/mm³)")
    ax.set_title("Atomic concentration C = ρ·N$_A$ / M")

    # (c) parity plot --------------------------------------------------------
    ax = fig.add_subplot(gs[1, 1])
    ref = np.array([m.radius_ref * 1e9 for m, _ in rows])
    calc = np.array([r.atomic_radius * 1e9 for _, r in rows])
    lo, hi = 0.115, 0.185
    ax.plot([lo, hi], [lo, hi], color=COLORS["muted"], lw=1.2, ls="--", zorder=1)
    ax.fill_between([lo, hi], [lo * 0.98, hi * 0.98], [lo * 1.02, hi * 1.02],
                    color=COLORS["muted"], alpha=0.15, lw=0, zorder=0)
    for (m, _), x, y in zip(rows, ref, calc):
        ax.scatter(x, y, s=60, color=COLORS[m.structure], edgecolor=COLORS["bg"],
                   linewidth=1.2, zorder=3)
    dev = np.abs(calc - ref) / ref * 100
    ax.text(0.04, 0.93, f"max deviation = {dev.max():.2f} %\nmean deviation = {dev.mean():.2f} %",
            transform=ax.transAxes, va="top", fontsize=10)
    ax.set_xlim(lo, hi); ax.set_ylim(lo, hi)
    ax.set_aspect("equal")
    ax.set_xlabel("Tabulated atomic radius (nm)")
    ax.set_ylabel("Computed atomic radius (nm)")
    ax.set_title("Validation (shaded band = ±2 %)")

    fig.text(0.07, 0.965, "BCC and FCC metals: computed structural parameters", fontsize=16,
             weight="bold", va="top")
    fig.subplots_adjust(top=0.90)
    return _finish(fig, path, show)
