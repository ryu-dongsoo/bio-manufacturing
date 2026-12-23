# Week 03 Lab: Fit Tolerance Stack-Up & 3D Optical Scan SPC Analysis

[🔙 English Main](../README.md) | [🇰🇷 한국어](../../ko/week3/README.md)

## Lab Scripts
1. **`lab01_tolerance_stackup.py`**: Computes ISO 286-2 `Ø50 mm` hole-basis fits (`H7/g6`, `H7/k6`, `H7/p6`) and axial tolerance stack-up (`Worst-Case` vs `RSS`) for a tractor transmission drive shaft–bearing–spacer assembly
2. **`lab02_spc_scan_deviation.py`**: Loads `assets/week03_scan_deviations.csv` (educational simulated data, `seed=202703`, `n=60`), computes subgroup `X̄` control limits and `Cp`/`Cpk` capability indices, and saves diagnostic plots

> **Data Notice**: `assets/week03_scan_deviations.csv` contains **simulated educational example data** generated with deterministic seed `202703` (not physical measurements)

## How to Run
```bash
python en/week3/lab01_tolerance_stackup.py
python en/week3/lab02_spc_scan_deviation.py
```

## Generated Outputs
- `en/week3/lab01_tolerance_stackup.png` (ISO fit tolerance zones and `Worst-Case` vs `RSS` distribution)
- `en/week3/lab02_spc_scan_deviation.png` (Subgroup `X̄` control chart and `Cp`/`Cpk` histogram)
