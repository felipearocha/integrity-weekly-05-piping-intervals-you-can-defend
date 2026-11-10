"""MAWP of a pipe at its next inspection, for a proposed inspection interval.

Follows API 570, 4th Edition (2016), 7.5: when the MAWP is recalculated, the
wall used is the measured thickness minus twice the estimated corrosion loss
before the date of the next inspection. MAWP = 2SEt/D is the form used in the
worked examples of API 570 Annex D.

Units: mm, MPa, mm/yr, years.
Limits: straight pipe, internal pressure only, thin wall. The structural
minimum thickness (API 570 7.6) is not checked here and can govern.
All values are synthetic.
"""
D_MM = 168.3          # outside diameter, NPS 6
S_MPA = 138.0         # allowable stress, assumed for the example
E = 1.0               # longitudinal joint factor, seamless pipe
DESIGN_MPA = 6.0      # design pressure
T_MEASURED_MM = 6.8   # thinnest reading on the line
RATE_MM_YR = 0.20     # governing corrosion rate
def mawp_mpa(wall_mm):
    return 2 * S_MPA * E * wall_mm / D_MM


for years in (5, 8):
    for losses in (1, 2):   # API 570 7.5: twice the loss
        wall = T_MEASURED_MM - losses * RATE_MM_YR * years
        mawp = mawp_mpa(wall)
        verdict = "holds" if mawp >= DESIGN_MPA else "FAILS"
        print(f"{years} yr, {losses}x loss:",
              f"wall {wall:.2f} mm,",
              f"MAWP {mawp:.2f} MPa, {verdict}")

t_required = DESIGN_MPA * D_MM / (2 * S_MPA * E)
half_life = (T_MEASURED_MM - t_required) / RATE_MM_YR / 2
print(f"required {t_required:.2f} mm,",
      f"half life {half_life:.1f} yr")
assert abs(t_required - 6.0 * 168.3 / 276.0) < 1e-9
assert abs(T_MEASURED_MM - 2 * RATE_MM_YR * 8 - 3.60) < 1e-9
assert abs(mawp_mpa(3.60) - 5.904) < 0.001
assert mawp_mpa(6.8 - 1.6) > DESIGN_MPA > mawp_mpa(6.8 - 3.2)
# the doubled loss check and the half life rule are the same statement
assert abs(mawp_mpa(T_MEASURED_MM - 2 * RATE_MM_YR * half_life) - DESIGN_MPA) < 1e-9
assert abs(half_life - 7.853) < 0.001
