# Week 04 Lab: Casting Processes & Solidification Mechanics

- **Author**: Dongsoo Ryu · Department of Biosystems Machinery Engineering, Jeonbuk National University (`ryudongsoo@jbnu.ac.kr`)
- **Course**: Spring 2027 Bioindustrial Mechanical Technology (Kalpakjian 8th Ed.)
- **Official Repository**: `https://github.com/ryu-dongsoo/bio-manufacturing`

---

## 1. Lab Files

| Filename | Description | Output Image |
| :--- | :--- | :--- |
| `lab01_chvorinov_riser_sizing.py` | Calculates `V/A` modulus, Chvorinov solidification time, optimal cylindrical riser (`H = D`, `SF = 1.2`), and linear pattern shrinkage allowance for 4 tractor casting shapes | `lab01_chvorinov_riser_sizing.png` |
| `lab02_casting_process_selector.py` | Weighted evaluation table and bar chart comparing 4 casting processes (sand, permanent mold, die casting, investment) by volume, alloy, wall thickness, and tolerance | `lab02_casting_process_selector.png` |

---

## 2. How to Run

```bash
python en/week4/lab01_chvorinov_riser_sizing.py
python en/week4/lab02_casting_process_selector.py
```

---

## 3. Verified Calculation Summary

### Lab 01 — Chvorinov Solidification Time & Riser Sizing (`C = 1.5 min/cm²`, `n = 2`, `SF = 1.2`, `H = D`)

| Part | Geometry (`cm`) | Volume `V` (`cm³`) | Area `A` (`cm²`) | `M_c` (`cm`) | `t_c` (`min`) | Target `M_r` (`cm`) | `t_r` (`min`) | All-Surface `D=H` (`mm`) | Bottom-Insul. `D=H` (`mm`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Gearbox Cover Plate** | `32×24×2.0` plate | `1536.0` | `1760.0` | `0.873` | `1.14` | `1.047` | `1.65` | `62.8` | `52.4` |
| **Pump Casing Sidewall** | `28×20×2.8` plate | `1568.0` | `1388.8` | `1.129` | `1.91` | `1.355` | `2.75` | `81.3` | `67.7` |
| **Gearbox Flange Ring** | `OD24/ID12×5.0` ring | `1696.5` | `1244.1` | `1.364` | `2.79` | `1.636` | `4.02` | `98.2` | `81.8` |
| **Flanged Hub Boss** | `D12×10.0` cylinder | `1131.0` | `603.2` | `1.875` | `5.27` | `2.250` | `7.59` | `135.0` | `112.5` |

- **Linear Pattern Shrinkage Allowance** (final part: `OD = 240.0 mm`, `ID = 120.0 mm`, `H = 50.0 mm`):
  - Gray Iron `GC250` / Ductile Iron `GCD450` (`1.0%`): `OD = 242.40 mm`, `ID = 121.20 mm`, `H = 50.50 mm`
  - Aluminum Alloy `AC4C` (`1.3%`): `OD = 243.12 mm`, `ID = 121.56 mm`, `H = 50.65 mm`
  - Cast Steel `SC450` (`2.0%`): `OD = 244.80 mm`, `ID = 122.40 mm`, `H = 51.00 mm`
- **Engineering Takeaway**: Compact hub boss (`M_c = 1.875 cm`) requires a conservative riser volume of `170.9%` of casting volume → insulating sleeves, exothermic topping, or external chills are required to raise casting yield

### Lab 02 — Casting Process Selection Evaluation Table (out of 5.00)

| Part Scenario | Requirements | Sand | Permanent Mold | Die Casting | Investment | Winner |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Tractor Engine Block** | 500/yr · `GC250` · `5.0 mm` · `±1.5 mm` | **`4.30`** | `2.57` | N/A | `3.67` | Sand Casting (Green) |
| **Irrigation Pump Impeller** | 3,000/yr · `STS304` · `2.5 mm` · `±0.25 mm` | `3.30` | N/A | N/A | **`4.56`** | Investment (Lost-Wax) |
| **Harvester Sensor Bracket** | 50,000/yr · `ADC12` · `1.8 mm` · `±0.10 mm` | `2.20` | `3.68` | **`4.93`** | `3.47` | Die Casting (Cold Ch.) |

---

## 4. Submission Checklist

- Verify zero runtime errors and confirm both PNG outputs
- Hand-check flange ring modulus `M_c = 1.364 cm` and `t_c = 2.79 min`
- Propose at least 2 yield-improvement measures for the oversized hub boss riser (`170.9%`)
- Disclose any generative AI assistance (tool name, prompt summary, textbook verification)
