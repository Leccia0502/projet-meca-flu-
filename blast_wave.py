# blast_wave.py -- Blast Wave Theory, forme du choc et pression (Anderson §4.8)
# Slab 2D, 1ere approximation : Anderson eq. 4.156 et 4.157

import numpy as np
import matplotlib.pyplot as plt
from params import C_D, MACH_LIST, gamma  # gamma = 1.4

# -- Formules -----------------------------------------------------------------

def shock_shape_bwt1(xi):
    """Anderson eq. 4.157 : r(x)/d, independant de M."""
    return 0.774 * C_D**(1/3) * xi**(2/3)

def cp_bwt1(xi):
    """Cp BWT 1ere approx, independant de M."""
    return 0.173 * C_D**(2/3) / xi**(2/3)

def p_over_pinf_bwt1(xi, M):
    """Anderson eq. 4.156 : p(x)/p_inf, depend de M via Cp."""
    return 1.0 + (gamma / 2.0) * M**2 * cp_bwt1(xi)

# -- Figures ------------------------------------------------------------------

def plot_shock_shape(save_path="fig1_choc.png"):
    xi = np.linspace(0.1, 10.0, 500)

    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(8, 5))

    colors = ["#00BFFF", "#FF6347"]
    styles = ["-", "--"]

    for M, color, ls in zip(MACH_LIST, colors, styles):
        ax.plot(xi, shock_shape_bwt1(xi), color=color, linestyle=ls, linewidth=2,
                label=f"M = {M}  (BWT 1ere approx)")

    ax.set_xlabel("x / d", fontsize=13)
    ax.set_ylabel("r(x) / d", fontsize=13)
    ax.set_title("Forme du choc -- Blast Wave Theory 1ere approx. (Anderson eq. 4.157)",
                 fontsize=12, pad=12)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.25)
    ax.set_xlim(0, 10)
    ax.set_ylim(0)
    ax.text(0.97, 0.08, "Note : r/d independant de M (courbes superposees)",
            transform=ax.transAxes, fontsize=9,
            ha="right", color="lightgray", style="italic")

    fig.tight_layout()
    fig.savefig(save_path, dpi=150)
    print(f"Figure sauvegardee : {save_path}")


def plot_pression(save_path="fig2_pression.png"):
    xi = np.linspace(0.1, 10.0, 500)

    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(8, 5))

    colors = ["#00BFFF", "#FF6347"]
    styles = ["-", "--"]

    for M, color, ls in zip(MACH_LIST, colors, styles):
        ax.plot(xi, p_over_pinf_bwt1(xi, M), color=color, linestyle=ls, linewidth=2,
                label=f"M = {M}  (BWT 1ere approx)")

    ax.set_xlabel("x / d", fontsize=13)
    ax.set_ylabel("p(x) / p$_\\infty$", fontsize=13)
    ax.set_title("Pression -- Blast Wave Theory 1ere approx. (Anderson eq. 4.156)",
                 fontsize=12, pad=12)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.25)
    ax.set_xlim(0, 10)
    ax.set_ylim(0)

    fig.tight_layout()
    fig.savefig(save_path, dpi=150)
    print(f"Figure sauvegardee : {save_path}")


def plot_cp(save_path="fig3_cp.png"):
    xi = np.linspace(0.1, 10.0, 500)

    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(xi, cp_bwt1(xi), color="#00BFFF", linewidth=2,
            label="Cp  (BWT 1ere approx, independant de M)")

    ax.set_xlabel("x / d", fontsize=13)
    ax.set_ylabel("$C_p$", fontsize=13)
    ax.set_title("Coefficient de pression -- Blast Wave Theory 1ere approx.",
                 fontsize=12, pad=12)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.25)
    ax.set_xlim(0, 10)
    ax.set_ylim(0)
    ax.text(0.97, 0.92, "Note : Cp independant de M (M=5 et M=30 superposees)",
            transform=ax.transAxes, fontsize=9,
            ha="right", color="lightgray", style="italic")

    fig.tight_layout()
    fig.savefig(save_path, dpi=150)
    print(f"Figure sauvegardee : {save_path}")

# -- Main ---------------------------------------------------------------------

if __name__ == "__main__":
    xi = np.linspace(0.1, 10.0, 5)
    print("Verification shock_shape_bwt1 :")
    print(f"  C_D = {C_D:.6f}  =>  C_D^(1/3) = {C_D**(1/3):.6f}")
    print(f"  {'x/d':>6}  {'r/d':>10}  {'Cp':>10}  {'p/pinf M=5':>12}  {'p/pinf M=30':>13}")
    for x in xi:
        print(f"  {x:6.1f}  {shock_shape_bwt1(x):10.6f}  {cp_bwt1(x):10.6f}"
              f"  {p_over_pinf_bwt1(x, 5):12.3f}  {p_over_pinf_bwt1(x, 30):13.3f}")
    print()
    plot_shock_shape()
    plot_pression()
    plot_cp()
    plt.show()  # affiche toutes les figures en meme temps
