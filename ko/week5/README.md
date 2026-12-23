# 5주차 실습: 소성가공 하중·동력 계산 (단조 · 압출 · 압연)

[🔙 한국어 메인](../README.md) | [🇺🇸 English](../../en/week5/README.md)

## 작성자
- **작성**: 유동수 · 전북대학교 생물산업기계공학과 (`ryudongsoo@jbnu.ac.kr`)
- **교과목**: 2027학년도 1학기 생물산업기계공작법 (Kalpakjian 제8판 기준)

## 실습 구성
1. **`lab01_forging_load_power.py`**: `SM45C` 기어 블랭크(Ø80×100 mm → h=50 mm) 냉간(20°C)·열간(1100°C) 업세팅 진변형률·유동응력·단조 하중·소요 동력·변형 에너지 계산 및 마찰계수(`μ`) 민감도 그래프(`lab01_forging_load_power.png`) 생성
2. **`lab02_extrusion_rolling_calc.py`**: `Al 6061` 형재 직접압출(Ø120 mm, `R = 4~40`) 온도별 압출압력·하중 및 `SS275` 강판 평판압연(8→6 mm, `R_roll = 250 mm`) 최대 압하량(`Δh_max = μ²R`)·압연하중·토크·동력 계산 및 그래프(`lab02_extrusion_rolling_calc.png`) 생성

## 실행 방법
```bash
python ko/week5/lab01_forging_load_power.py
python ko/week5/lab02_extrusion_rolling_calc.py
```

## 참고 안내
- 본 스크립트의 유동응력 상수(`K`, `n`, `C`, `m`, `k`)는 **교육용 표준 교과서 참고값**(Kalpakjian 제8판 범위)
- 실제 현장 설계 시 재료 시험 성적서 및 금형 윤활 시험값 대조 필수
