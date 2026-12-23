# 7주차 실습: 적층제조(3D 프린팅) 공정 비교 & DfAM 설계 검토

[🔙 한국어 메인](../README.md) | [🇺🇸 English](../../en/week7/README.md)

## 실습 구성
1. **`lab01_am_orientation_cost.py`**: 경량 농기계 센서 브래킷의 적층 방향(`0°/45°/90°`) × 적층 높이(`0.12/0.20/0.28 mm`) × 소재(`PLA/PETG/PA-CF`) 27개 조합의 출력 시간·서포트 부피·재료비·장비비·총 제작비 비교 및 다중 막대 차트(`lab01_am_orientation_cost.png`) 생성
2. **`lab02_dfam_design_audit.py`**: 최소 벽두께·오버행 각도·수평 구멍 직경·보스 종횡비·부품 통합 수·경량화율 6항목 DfAM 설계 검토표 및 적층(`FDM`/`SLS`) vs `CNC` 손익분기 비교 그래프(`lab02_dfam_design_audit.png`) 생성

## 실행 방법
```bash
python ko/week7/lab01_am_orientation_cost.py
python ko/week7/lab02_dfam_design_audit.py
```

## 안내 사항
- 모든 수치 변수는 수업 이해용 교육 가정 모델 기준으로 구성
- 공개 질문 및 결과 토론은 [GitHub Issues → 공개 토론](https://github.com/ryu-dongsoo/bio-manufacturing/issues/new/choose) 이용
