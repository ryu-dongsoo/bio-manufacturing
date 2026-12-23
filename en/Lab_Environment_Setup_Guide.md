# 🛠️ Lab Environment Setup Guide (English)

[🔙 English Main](./README.md)

---

## 1. Required Open-Source Tools

| Tool | Version | Purpose | Download |
| :--- | :---: | :--- | :--- |
| **Python** | `3.10+` | Break-even, solidification, forming load, materials matrix, Taylor tool life | [python.org](https://www.python.org/downloads/) |
| **VS Code** | Latest | Code editor & Git integration | [code.visualstudio.com](https://code.visualstudio.com/) |
| **Git** | Latest | Cloning repos & submitting assignments | [git-scm.com](https://git-scm.com/) |
| **FreeCAD** | `1.0+` | 3D STEP cross-section & DFM inspection | [freecad.org](https://www.freecad.org/) |
| **OrcaSlicer / PrusaSlicer** | Latest | Week 7 DfAM slicing & cost comparison | Official releases |

---

## 2. Install Dependencies & Smoke Test

```bash
git clone https://github.com/ryu-dongsoo/bio-manufacturing.git
cd bio-manufacturing
pip install -r requirements.txt
python en/week1/lab01_breakeven_analysis.py
```

If `en/week1/lab01_breakeven_analysis.png` is created with no errors, your setup is ready.

---

## 3. Submitting Graded Assignments (GitHub Classroom)

1. Click the weekly **GitHub Classroom invite link** on JBNU LMS to create your private repository.
2. Complete `assignment.py` and `SUBMISSION_REPORT.md`, then verify locally with `pytest -q`.
3. Push before the deadline:
   ```bash
   git add .
   git commit -m "submit: Week01 202412345 StudentName"
   git push origin main
   ```
   *(Web upload via `Add file → Upload files` is also accepted.)*
