# 6주차 실습: 판금 굽힘·스프링백 계산 & 사출성형 형체력·DFM 점검

[🔙 한국어 메인](../README.md) | [🇺🇸 English](../../en/week6/README.md)

## 작성자
- 유동수 · 전북대학교 생물산업기계공학과 (`ryudongsoo@jbnu.ac.kr`)

## 실습 구성
1. **`lab01_sheet_bending_springback.py`**: 콤바인 `SPCC`·`SUS304` 판금 커버의 굽힘여유(`BA`), 전개길이(`L_flat`), 최대 전단하중(`F = 0.7·UTS·t·L`), `R/t` 비율별 스프링백 보정각(`Δα`) 계산 및 그래프 생성
2. **`lab02_injection_molding_dfm.py`**: 정밀 파종기 배종판(`POM`)·방제기 노즐 하우징(`PA66-GF30`)·센서 방수 케이스(`PC/ABS`)의 사출 형체력(`F_clamp`), 최소 냉각시간(`t_cool`) 추정 및 DFM 6항목 결함 점검표 시각화

## 실행 방법
```bash
python ko/week6/lab01_sheet_bending_springback.py
python ko/week6/lab02_injection_molding_dfm.py
```

## 생성 산출물
- `ko/week6/lab01_sheet_bending_springback.png`
- `ko/week6/lab02_injection_molding_dfm.png`
