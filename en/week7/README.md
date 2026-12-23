# Week 07 Lab: Additive Manufacturing (3D Printing) & DfAM Design Audit

[🔙 English Main](../README.md) | [🇰🇷 한국어](../../ko/week7/README.md)

## Lab Scripts
1. **`lab01_am_orientation_cost.py`**: Compares 27 combinations of build orientation (`0°/45°/90°`), layer height (`0.12/0.20/0.28 mm`), and material (`PLA/PETG/PA-CF`) for a lightweight agricultural sensor bracket — computes print time, support volume, material cost, machine cost, total cost, and saves `lab01_am_orientation_cost.png`
2. **`lab02_dfam_design_audit.py`**: Evaluates a 6-item DfAM design audit (minimum wall thickness, overhang angle, horizontal hole diameter, boss aspect ratio, part count reduction, mass reduction) and plots AM (`FDM`/`SLS`) vs `CNC` break-even curves (`lab02_dfam_design_audit.png`)

## How to Run
```bash
python en/week7/lab01_am_orientation_cost.py
python en/week7/lab02_dfam_design_audit.py
```

## Notes
- All cost and geometry constants are educational model-based assumptions
- Share questions and results via [GitHub Issues](https://github.com/ryu-dongsoo/bio-manufacturing/issues/new/choose)
