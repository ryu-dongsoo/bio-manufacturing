# Week 05 Lab: Bulk Forming Load & Power (Forging · Extrusion · Rolling)

[🔙 English Home](../README.md) | [🇰🇷 한국어](../../ko/week5/README.md)

## Author
- **Instructor**: Dongsoo Ryu · Department of Biosystems Machinery Engineering, Jeonbuk National University (`ryudongsoo@jbnu.ac.kr`)
- **Course**: Spring 2027 Bioindustrial Mechanical Technology (Kalpakjian 8th Ed.)

## Lab Scripts
1. **`lab01_forging_load_power.py`**: `SM45C` gear blank (Ø80×100 mm → h=50 mm) cold (20°C) vs hot (1100°C) upsetting true strain, flow stress, forging load, required power, deformation work, and friction coefficient (`μ`) sensitivity plot (`lab01_forging_load_power.png`)
2. **`lab02_extrusion_rolling_calc.py`**: `Al 6061` direct extrusion (Ø120 mm, `R = 4–40`) pressure and force across temperatures plus `SS275` flat rolling (8→6 mm, `R_roll = 250 mm`) max draft (`Δh_max = μ²R`), roll force, torque, power, and plot (`lab02_extrusion_rolling_calc.png`)

## Run Commands
```bash
python en/week5/lab01_forging_load_power.py
python en/week5/lab02_extrusion_rolling_calc.py
```

## Notes
- Flow stress constants (`K`, `n`, `C`, `m`, `k`) represent **standard textbook reference values** (Kalpakjian 8th Ed. ranges)
- Cross-check with certified mill test reports and lubricant trials for industrial tooling design
