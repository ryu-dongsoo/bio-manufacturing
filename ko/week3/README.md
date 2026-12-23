# 3주차 실습: 끼워맞춤·공차 누적 계산 및 3D 광학스캔 SPC 분석

[🔙 한국어 메인](../README.md) | [🇺🇸 English](../../en/week3/README.md)

## 실습 구성
1. **`lab01_tolerance_stackup.py`**: KS B ISO 286-2 기준 `Ø50 mm` 구멍기준식 끼워맞춤(`H7/g6`·`H7/k6`·`H7/p6`) 틈새·죔새 계산 및 트랙터 변속기 구동축-베어링-스페이서 조립체 축방향 공차 누적(`Worst-Case` vs `RSS`) 시각화
2. **`lab02_spc_scan_deviation.py`**: `assets/week03_scan_deviations.csv`(시뮬레이션 예제 데이터, `seed=202703`, `n=60`) 로드 → 부분군 `X̄` 관리도, 히스토그램, 공정능력 지수(`Cp`, `Cpk`) 계산 및 그래프 생성

> **데이터 안내**: `assets/week03_scan_deviations.csv`는 실제 측정값이 아닌 교육용 **시뮬레이션 예제 데이터**(결정적 난수 시드 `202703`)

## 실행 방법
```bash
python ko/week3/lab01_tolerance_stackup.py
python ko/week3/lab02_spc_scan_deviation.py
```

## 산출물
- `ko/week3/lab01_tolerance_stackup.png` (끼워맞춤 공차역 및 `Worst-Case` vs `RSS` 분포)
- `ko/week3/lab02_spc_scan_deviation.png` (부분군 `X̄` 관리도 및 `Cp`/`Cpk` 히스토그램)
