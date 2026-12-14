"""Visualisations for the diamond-cubic module."""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from diamond import COORDINATION, DIAMOND_BASIS, PACKING_FACTORS, DiamondResult

COLORS = {
    "sub_a": "#3A7CA5", "sub_b": "#F2A541", "accent": "#E4572E",
    "ink": "#22223B", "muted": "#8D99AE", "grid": "#E6E8EB", "bg": "#FBFBFA",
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


def _sphere(ax, c, r, color, res=36):
    u = np.linspace(0, 2 * np.pi, res)
    v = np.linspace(0, np.pi, res)
    ax.plot_surface(c[0] + r * np.outer(np.cos(u), np.sin(v)),
                    c[1] + r * np.outer(np.sin(u), np.sin(v)),
                    c[2] + r * np.outer(np.ones_like(u), np.cos(v)),
                    color=color, linewidth=0, antialiased=True, shade=True)


def _cell_atoms():
    """Atoms of the conventional cell incl. boundary images: [(pos, sublattice)]."""
    seen, out = set(), []
    for idx, base in enumerate(DIAMOND_BASIS):
        sub = "sub_a" if idx < 4 else "sub_b"
        for di in (0, 1):
            for dj in (0, 1):
                for dk in (0, 1):
                    p = (base[0] + di, base[1] + dj, base[2] + dk)
                    if max(p) <= 1 + 1e-9:
                        key = tuple(round(c, 6) for c in p)
                        if key not in seen:
                            seen.add(key)
                            out.append((p, sub))
    return out


def _cube_edges(ax):
    corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for p in corners:
        for q in corners:
            if sum(abs(i - j) for i, j in zip(p, q)) == 1 and p < q:
                ax.plot(*zip(p, q), color=COLORS["muted"], lw=0.9, alpha=0.7)


def _setup_3d(ax, elev=20, azim=-58):
    ax.set_box_aspect((1, 1, 1))
    ax.set_xlim(-0.1, 1.1); ax.set_ylim(-0.1, 1.1); ax.set_zlim(-0.1, 1.1)
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()


def _draw_cell(ax):
    atoms = _cell_atoms()
    _cube_edges(ax)
    d = math.sqrt(3) / 4
    for i, (p, _) in enumerate(atoms):          # covalent bonds
        for q, _ in atoms[i + 1:]:
            if abs(math.dist(p, q) - d) < 1e-6:
                ax.plot(*zip(p, q), color=COLORS["ink"], lw=2.0, alpha=0.75)
    for p, sub in atoms:
        _sphere(ax, p, 0.055, COLORS[sub])
    _setup_3d(ax)
    ax.legend(handles=[
        Line2D([], [], marker="o", ls="", color=COLORS["sub_a"], label="FCC sublattice A (14 sites on cell)"),
        Line2D([], [], marker="o", ls="", color=COLORS["sub_b"], label="shifted sublattice B (¼,¼,¼)"),
        Line2D([], [], color=COLORS["ink"], lw=2, label="covalent bond"),
    ], loc="lower center", bbox_to_anchor=(0.5, -0.1), fontsize=8.5)


def plot_result(res: DiamondResult, label: str, path, show: bool = False):
    """Unit cell, packing-factor comparison and numerical results."""
    apply_style()
    fig = plt.figure(figsize=(15, 5.6))
    gs = GridSpec(1, 3, width_ratios=[1.1, 0.9, 1.0], wspace=0.18, figure=fig)

    ax1 = fig.add_subplot(gs[0], projection="3d")
    _draw_cell(ax1)
    ax1.set_title("Diamond-cubic unit cell")

    ax2 = fig.add_subplot(gs[1])
    names = ["SC", "BCC", "FCC", "Diamond"]
    vals = [PACKING_FACTORS[k] for k in names]
    bars = ax2.bar(names, vals, color=[COLORS["muted"]] * 3 + [COLORS["accent"]], width=0.62)
    for b, v in zip(bars, vals):
        ax2.text(b.get_x() + b.get_width() / 2, v + 0.015, f"{v:.3f}", ha="center", fontsize=10)
    ax2.set_ylim(0, 0.85)
    ax2.set_ylabel("Atomic packing factor")
    ax2.set_axisbelow(True)
    ax2.grid(axis="x", visible=False)
    ax2.set_title("Packing factor by lattice")

    ax3 = fig.add_subplot(gs[2])
    ax3.set_axis_off(); ax3.set_title("Results")
    pd = res.planar_densities_cm2
    rows = [
        ("Atoms per unit cell, n", f"{8}   (coordination {COORDINATION})"),
        ("Lattice parameter, a", f"{res.lattice_parameter * 1e9:.4f} nm  ({res.lattice_parameter * 1e10:.3f} Å)"),
        ("Bond length d = √3a/4", f"{res.bond_length * 1e10:.3f} Å"),
        ("Atomic radius R = d/2", f"{res.atomic_radius * 1e10:.3f} Å"),
        ("Atomic density", f"{res.atomic_density_cm3:.3e} atoms/cm³"),
        ("Packing factor", f"{res.packing_factor:.3f}"),
        ("Planar density (100 | 110 | 111)",
         f"{pd[(1,0,0)]:.2e} | {pd[(1,1,0)]:.2e} | {pd[(1,1,1)]:.2e} cm⁻²"),
    ]
    y = 0.93
    for lab, val in rows:
        ax3.text(0.0, y, lab, transform=ax3.transAxes, color=COLORS["muted"], fontsize=9.5)
        ax3.text(0.0, y - 0.055, val, transform=ax3.transAxes, fontsize=11.5, weight="bold")
        y -= 0.135

    fig.text(0.02, 0.98, f"{label}: diamond-cubic structure analysis", fontsize=16, weight="bold", va="top")
    fig.text(0.02, 0.925,
             f"Input: density = {res.density:,.0f} kg/m³   ·   molar mass = {res.molar_mass * 1e3:.3f} g/mol",
             fontsize=10.5, color=COLORS["muted"], va="top")
    fig.subplots_adjust(top=0.80, bottom=0.1)
    return _finish(fig, path, show)


# --------------------------------------------------------------------------
_PLANES = {
    # name: (key for density, plane normal used for drawing, offset d, polygon)
    "(100)": ((1, 0, 0), (0, 0, 1), 0, [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]),
    "(110)": ((1, 1, 0), (1, 1, 0), 1, [(1, 0, 0), (0, 1, 0), (0, 1, 1), (1, 0, 1)]),
    "(111)": ((1, 1, 1), (1, 1, 1), 1, [(1, 0, 0), (0, 1, 0), (0, 0, 1)]),
}


def plot_planes(res: DiamondResult, label: str, path, show: bool = False):
    """Atoms lying on the (100), (110) and (111) planes with planar densities."""
    apply_style()
    fig = plt.figure(figsize=(15, 5.6))
    pd = res.planar_densities_cm2
    atoms = _cell_atoms()
    for idx, (name, (key, normal, d, poly)) in enumerate(_PLANES.items()):
        ax = fig.add_subplot(1, 3, idx + 1, projection="3d")
        _cube_edges(ax)
        ax.add_collection3d(Poly3DCollection([poly], facecolor=COLORS["accent"], alpha=0.22,
                                             edgecolor=COLORS["accent"], linewidths=1.4))
        n = np.array(normal, float)
        on = [p for p, _ in atoms if abs(n @ np.array(p) - d) < 1e-9]
        off = [p for p, _ in atoms if abs(n @ np.array(p) - d) >= 1e-9]
        if off:
            ax.scatter(*zip(*off), s=28, color=COLORS["muted"], alpha=0.7, depthshade=False)
        ax.scatter(*zip(*on), s=95, color=COLORS["accent"], edgecolor=COLORS["bg"],
                   linewidth=1.2, depthshade=False)
        _setup_3d(ax, elev=22, azim=-55)
        ax.set_title(f"{name} plane")
        ax.text2D(0.5, 0.02, f"{pd[key]:.2e} atoms/cm²", transform=ax.transAxes,
                  ha="center", fontsize=12.5, weight="bold")
    fig.text(0.02, 0.98, f"{label}: planar atomic density", fontsize=16, weight="bold", va="top")
    fig.text(0.02, 0.925,
             "Orange = atoms on the plane; grey = other atoms of the cell. Values use the exact lattice parameter above.",
             fontsize=10.5, color=COLORS["muted"], va="top")
    fig.subplots_adjust(top=0.82, bottom=0.04, wspace=0.05)
    return _finish(fig, path, show)
