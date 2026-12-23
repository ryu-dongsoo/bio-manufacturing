# Week 06 Lab: Sheet-Metal Bending/Springback & Injection Molding DFM

[🔙 English Main](../README.md) | [🇰🇷 한국어](../../ko/week6/README.md)

## Author
- Dongsoo Ryu · Department of Biosystems Machinery Engineering, Jeonbuk National University (`ryudongsoo@jbnu.ac.kr`)

## Lab Scripts
1. **`lab01_sheet_bending_springback.py`**: Computes bend allowance (`BA`), flat length (`L_flat`), max shearing force (`F = 0.7·UTS·t·L`), and springback overbend angle (`Δα`) vs. `R/t` for `SPCC` and `SUS304` combine covers
2. **`lab02_injection_molding_dfm.py`**: Estimates clamping force (`F_clamp`), minimum cooling time (`t_cool`), and 6-item DFM defect audit scores for a precision seeder metering plate (`POM`), sprayer nozzle housing (`PA66-GF30`), and sensor waterproof case (`PC/ABS`)

## How to Run
```bash
python en/week6/lab01_sheet_bending_springback.py
python en/week6/lab02_injection_molding_dfm.py
```

## Generated Figures
- `en/week6/lab01_sheet_bending_springback.png`
- `en/week6/lab02_injection_molding_dfm.png`
