# 📝 Weekly Quiz Bank (English)

[🔙 English Main](./README.md)

---

## Week 01. Smart Manufacturing, Safety & DFM

1. **Approximately what percentage of total manufacturing cost is locked in during early design?**
   - **Answer**: **70–80%** (the core justification for Concurrent Engineering and DFM/DFA).
2. **Compute the break-even quantity `Q_BE` between AM (`F=50,000, v=12,000 KRW`) and CNC (`F=600,000, v=4,500 KRW`).**
   - **Derivation**: `Q_BE = (600,000 − 50,000) / (12,000 − 4,500) ≈ 73.3 units` (CNC wins from `74+` units).
3. **Why are cotton gloves strictly prohibited around rotating lathes, drills, and mills?**
   - **Answer**: Loose fibers can snag on rotating chucks/tools and pull the operator's hand into the machine.

---

## Week 02. Engineering Materials, Heat & Surface Treatment

1. **Which crystal structure (`APF = 0.74`, 12 slip systems) provides the best cold formability?**
   - **Answer**: **FCC (Face-Centered Cubic)** — e.g., `Al`, `Cu`, `γ-Fe`, `SUS304`.
2. **Estimate `UTS` of a carbon steel with `HB = 200`.**
   - **Derivation**: `UTS ≈ 3.45 × 200 = 690 MPa`.
3. **Why is tempering mandatory immediately after quenching steel?**
   - **Answer**: To relieve brittleness/internal stress in as-quenched martensite and restore **toughness**.
4. **Which alloying element distinguishes `SUS316` from `SUS304` for acidic/saline food-contact environments?**
   - **Answer**: **Molybdenum (Mo)** — significantly improves pitting corrosion resistance.

---

## Week 03. Precision Metrology, GD&T & 3D Optical Scan

1. **Compute min/max clearance for `Ø50 H7/g6` (`H7: 50.000–50.025`, `g6: 49.975–49.991 mm`).**
   - **Derivation**: Min `+9.0 μm`, Max `+50.0 μm` (always clearance fit).
2. **Why does `RSS (±3σ)` narrow stack-up tolerance compared to `Worst-Case`?**
   - **Answer**: Assuming independent random errors reduces total band (`±0.1350 → ±0.0626 mm`, `−53.6%`), provided process capability (`Cpk ≥ 1.33`) is controlled.

---

## Week 04. Casting Processes & Solidification Mechanics

1. **Why is riser modulus sized larger than casting modulus in Chvorinov's rule (`t = C·(V/A)ⁿ`)?**
   - **Answer**: So the riser solidifies last (`t_r ≥ 1.2·t_c`) and continuously feeds shrinkage cavities.
2. **Which alloy needs the largest pattern shrinkage allowance (`GC250 1.0%`, `AC4C 1.3%`, `SC450 2.0%`)?**
   - **Answer**: Cast steel **`SC450 (2.0%)`** (`240.0 mm` final → `244.80 mm` pattern).

---

## Week 05. Bulk Forming: Forging, Rolling, Extrusion & Drawing

1. **What is the cold (`20°C`) vs. hot (`1100°C`) peak upsetting force ratio for the `SM45C` gear blank?**
   - **Answer**: **`6.22×`** (`9.834 MN` cold vs. `1.580 MN` hot).
2. **Calculate maximum flat-rolling draft `Δh_max` for `R = 250 mm` and `μ = 0.10`.**
   - **Derivation**: `Δh_max = μ²·R = 0.01 × 250 = 2.50 mm`.

---

## Week 06. Sheet Metal Forming & Plastic Injection Molding

1. **How does total shearing force change from `SPCC` (`340 MPa`) to `SUS304` (`580 MPa`) at `t = 2.0 mm`?**
   - **Derivation**: `472.21 kN → 805.53 kN` (`~1.71×`), with springback increasing from `0.41°` to `0.58°`.
2. **If wall thickness rises from `3.0 mm` to `4.5 mm`, how much longer is cooling time (`t_cool ∝ t²`)?**
   - **Derivation**: `1.5² = 2.25×` (`16.2 s → 36.6 s`).

---

## Week 07. Additive Manufacturing (3D Printing) & DfAM

1. **Why follow the `45°` overhang rule in FDM printing?**
   - **Answer**: To minimize support volume, print time, and post-processing damage while keeping self-supporting stability.
2. **In the sensor-bracket example, what is the `FDM ↔ CNC` break-even quantity?**
   - **Answer**: **`67.0 units`** (`10 → FDM`, `75 → SLS`, `200 → CNC`).
