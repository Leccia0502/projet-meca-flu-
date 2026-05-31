# params.py -- Constantes physiques et conditions de vol
# Slab hypersonique 2D a nez emousse, altitude 30 km (ISA)

import numpy as np

# -- Gaz ----------------------------------------------------------------------
gamma  = 1.4          # rapport des chaleurs specifiques (air)
R_gaz  = 287.0        # J/(kg.K), constante specifique de l'air
cp     = gamma * R_gaz / (gamma - 1)   # J/(kg.K)

# -- Atmosphere standard ISA a 30 km -----------------------------------------
T_inf   = 226.5       # K
p_inf   = 1197.0      # Pa
rho_inf = 0.01841     # kg/m3

# Vitesse du son et enthalpie specifique a l'infini
a_inf  = np.sqrt(gamma * R_gaz * T_inf)   # m/s
h_inf  = cp * T_inf                        # J/kg

# -- Geometrie du slab --------------------------------------------------------
d       = 0.5         # m, epaisseur du slab (= 2 x demi-hauteur = 2 x r_nez)
L_slab  = 1.0         # m, longueur du slab
C_D     = 4.0 / 3.0   # coefficient trainee newtonien, hemicylindre 2D

# -- Conditions de vol pour M=5 et M=30 --------------------------------------
MACH_LIST = [5, 30]

def flight_conditions(M):
    """Retourne (V_inf, h0) pour un nombre de Mach donne."""
    V_inf = M * a_inf                  # m/s
    h0    = h_inf + 0.5 * V_inf**2    # J/kg, enthalpie totale
    return V_inf, h0

# -- Affichage de verification ------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("   PARAMETRES -- Slab hypersonique, altitude 30 km")
    print("=" * 55)
    print(f"  gamma      = {gamma}")
    print(f"  R_gaz      = {R_gaz} J/(kg.K)")
    print(f"  cp         = {cp:.2f} J/(kg.K)")
    print(f"  T_inf      = {T_inf} K")
    print(f"  p_inf      = {p_inf} Pa")
    print(f"  rho_inf    = {rho_inf} kg/m3")
    print(f"  a_inf      = {a_inf:.3f} m/s")
    print(f"  h_inf      = {h_inf:.1f} J/kg")
    print(f"  d          = {d} m")
    print(f"  L_slab     = {L_slab} m")
    print(f"  C_D        = {C_D:.6f}")
    print()
    for M in MACH_LIST:
        V, h0 = flight_conditions(M)
        print(f"  M = {M:2d}  ->  V_inf = {V:9.2f} m/s   h0 = {h0:.4e} J/kg")
    print("=" * 55)
