"""Gel percolation network, BaSO4 concentration tiers, and Liesegang ring model for EP145 (§14.9 凝胶).

Fu Xiancai, Physical Chemistry (6th ed., Vol. 2), §14.9, pp. 476-480:
- Bicontinuous gel definition (solid-liquid / solid-gas), >95% liquid hydrogel, KCl + agar salt bridge, xerogel.
- Classification (p. 477):
    (1) Elastic (reversible) gels: rubber, agar, gelatin; volume shrinks on drying, reversible re-gelation,
        selective solvent absorption (rubber absorbs benzene not water; gelatin absorbs water not benzene).
    (2) Rigid (irreversible) gels: SiO2, TiO2, Al2O3, V2O5; rigid porous skeleton, constant dry volume,
        irreversible dehydration, non-selective capillary absorption of wetting liquids.
- Formation (p. 478): dispersion vs condensation ((1) temperature, (2) solvent exchange,
    (3) electrolyte & Hofmeister lyotropic series:
        SO4^2- > C4H4O6^2- > CH3COO^- > Cl^- > NO3^- > ClO3^- > Br^- > I^- > SCN^-
        (before Cl^- accelerates gelation; after Cl^- inhibits gelation),
    (4) chemical reaction Ba(SCN)2 + MgSO4 -> BaSO4:
        1e-5..1e-4 mol/dm^3 -> sol; 0.02..0.1 mol/dm^3 -> crystalline precipitate; 2..3 mol/dm^3 -> gel;
        crosslinking reaction).
- Properties (pp. 478-480):
    (1) Swelling (limited vs unlimited, swelling pressure "湿木裂石"),
    (2) Syneresis / desizing (离浆出汗),
    (3) Thixotropy (凝胶 <-> 溶胶 isothermal shake/rest cycle),
    (4) Adsorption by porous rigid xerogel,
    (5) Sieving diffusion (gel chromatography & dialysis membranes),
    (6) Chemical reaction without convection: Fig. 14.27 Liesegang rings (AgNO3 + K2Cr2O7 -> Ag2Cr2O7
        in gelatin, supersaturation + local depletion blank zones, outward widening spacing).
- Flory-Stockmayer tree gelation threshold (pcx-759):
    Mean outgoing branches B = (f - 1) p, critical bond threshold p_c = 1 / (f - 1).
"""

HOFMEISTER_ANIONS = [
    "SO₄²⁻", "C₄H₄O₆²⁻", "CH₃COO⁻", "Cl⁻", "NO₃⁻", "ClO₃⁻", "Br⁻", "I⁻", "SCN⁻"
]

CUP_TILT_DEG = 45.0  # Lab tilt test angle in degrees
HYDROGEL_WATER_PCT = 96.0  # Typical >95% liquid content in fresh gelatin hydrogel (p. 477)


def _check_tree_inputs(f_ports: float, p_conn: float):
    f_int = int(round(f_ports))
    if abs(f_ports - f_int) > 1e-6 or f_int < 3:
        raise ValueError("Junction functionality f must be an integer >= 3")
    if not (0.0 <= p_conn <= 1.0):
        raise ValueError("Connection probability p must satisfy 0 <= p <= 1")
    return f_int


def critical_prob(f_ports: int = 4) -> float:
    """Flory-Stockmayer critical bond probability p_c = 1 / (f - 1)."""
    f_int = _check_tree_inputs(f_ports, 0.5)
    return 1.0 / float(f_int - 1)


def branching_factor(f_ports: int, p_conn: float) -> float:
    """Mean new outgoing branches per junction step: B = (f - 1) * p (pcx-759)."""
    f_int = _check_tree_inputs(f_ports, p_conn)
    return float(f_int - 1) * p_conn


def gel_spanning_fraction(f_ports: int, p_conn: float) -> float:
    """Flory-Stockmayer infinite-network gel mass/node fraction w_gel in [0, 1]."""
    f_int = _check_tree_inputs(f_ports, p_conn)
    if p_conn <= 1.0 / float(f_int - 1):
        return 0.0
    if p_conn >= 1.0:
        return 1.0
    # Solve extinction probability q = (1 - p + p * q)^(f - 1) for unique root q in (0, 1)
    lo, hi = 0.0, 1.0 - 1e-9
    for _ in range(64):
        mid = 0.5 * (lo + hi)
        val = (1.0 - p_conn + p_conn * mid) ** (f_int - 1) - mid
        if val > 0:
            lo = mid
        else:
            hi = mid
    q = 0.5 * (lo + hi)
    return max(0.0, 1.0 - (1.0 - p_conn + p_conn * q) ** f_int)


def tree_gel_state(f_ports: float = 4, p_conn: float = 0.40, gen_k: float = 5) -> dict:
    """Complete tree percolation state for functionality f, bond probability p, generation k."""
    f_int = _check_tree_inputs(f_ports, p_conn)
    k_int = int(round(gen_k))
    if k_int < 1 or abs(gen_k - k_int) > 1e-6:
        raise ValueError("Generation count k must be a positive integer")
    pc = critical_prob(f_int)
    b_val = branching_factor(f_int, p_conn)
    bk = b_val ** k_int
    w_gel = gel_spanning_fraction(f_int, p_conn)
    is_gel = b_val > 1.0 + 1e-9
    return {
        "f": f_int,
        "p": p_conn,
        "k": k_int,
        "p_c": pc,
        "B": b_val,
        "B_pow_k": bk,
        "is_gel": is_gel,
        "gel_pct": 100.0 * w_gel,
        "surface_angle_deg": CUP_TILT_DEG if is_gel else 0.0,
    }


def baso4_reaction_regime(conc_mol_dm3: float) -> str:
    """Textbook p. 478 Ba(SCN)2 + MgSO4 -> BaSO4 concentration morphology tiers."""
    if conc_mol_dm3 <= 0:
        raise ValueError("Reactant concentration must be positive")
    if conc_mol_dm3 <= 5.0e-4:
        return "sol"
    if conc_mol_dm3 < 0.5:
        return "crystal"
    return "gel"


def liesegang_rings(r1_mm: float = 6.0, spacing_coeff: float = 0.28, count: int = 5) -> list[dict]:
    """Fig. 14.27 (p. 480) Liesegang concentric ring radii & widths (Jablczynski spacing law)."""
    if r1_mm <= 0 or spacing_coeff <= 0 or count < 2:
        raise ValueError("Invalid Liesegang ring parameters")
    rings = []
    for idx in range(count):
        r_n = r1_mm * ((1.0 + spacing_coeff) ** idx)
        w_n = 0.85 * ((1.0 + 0.65 * spacing_coeff) ** idx)
        gap_prev = r_n - rings[-1]["r_mm"] if rings else 0.0
        rings.append({"ring": idx + 1, "r_mm": r_n, "gap_mm": gap_prev, "width_mm": w_n})
    return rings


def practice_calc(f_ports: float, p_conn: float, gen_k: float):
    """Worksheet calculator: returns (p_c, B, B^k, gel_pct, held_surface_angle_deg)."""
    st = tree_gel_state(f_ports, p_conn, gen_k)
    return (
        round(st["p_c"], 3),
        round(st["B"], 2),
        round(st["B_pow_k"], 2),
        round(st["gel_pct"], 1),
        round(st["surface_angle_deg"], 1),
    )


def verify():
    """Verify pcx-759 tree thresholds, BaSO4 concentration regimes, and Fig. 14.27 Liesegang spacing."""
    # pcx-759 chilled 4.0% gelatin model (f=4, p=0.40, k=5): p_c=0.333, B=1.20 > 1, gel holds 45.0 deg
    assert practice_calc(4, 0.40, 5) == (0.333, 1.2, 2.49, 54.2, 45.0)
    # pcx-759 under-threshold sol (f=4, p=0.30, k=5): p_c=0.333, B=0.90 < 1, slips to 0.0 deg
    assert practice_calc(4, 0.30, 5) == (0.333, 0.9, 0.59, 0.0, 0.0)
    # Critical boundary f=3 -> p_c=0.500
    assert practice_calc(3, 0.50, 4) == (0.5, 1.0, 1.0, 0.0, 0.0)
    assert practice_calc(3, 0.65, 4)[1] == 1.3
    # Textbook p. 478 BaSO4 tiers: 1e-4 -> sol, 0.05 -> crystal, 2.5 -> gel
    assert baso4_reaction_regime(1.0e-4) == "sol"
    assert baso4_reaction_regime(0.05) == "crystal"
    assert baso4_reaction_regime(2.5) == "gel"
    # Textbook p. 480 Fig. 14.27 Liesegang rings: inter-ring gaps and widths strictly increase outward
    rings = liesegang_rings(6.0, 0.28, 5)
    gaps = [r["gap_mm"] for r in rings[1:]]
    widths = [r["width_mm"] for r in rings]
    assert all(gaps[i] < gaps[i + 1] for i in range(len(gaps) - 1))
    assert all(widths[i] < widths[i + 1] for i in range(len(widths) - 1))


def invalid():
    """Trigger domain ValueError for out-of-range bond probability."""
    return tree_gel_state(4, 1.25, 5)
