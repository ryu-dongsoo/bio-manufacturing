# 2주차 실습: 재료 선정 매트릭스 & 열처리 상충 곡선

[🔙 한국어 메인](../README.md) | [🇺🇸 English](../../en/week2/README.md)

## 실습 구성
1. **`lab01_material_selection_matrix.py`**: `assets/ks_materials_db.csv` 로드 → `assert abs(sum(w) - 1.0) < 1e-6` 검증 → 경운날·정밀 파종기 배종판·식품 호퍼 가중합 순위 출력 및 5축 레이더 차트 생성
2. **`lab02_heat_treatment_tradeoff.py`**: 중탄소/합금강 뜨임 온도별 경도(`HRC`) vs 충격인성 상충 곡선(교육용 모델) 및 `UTS ≈ 3.45 × HB` 환산 검증

## 실행 방법
```bash
python ko/week2/lab01_material_selection_matrix.py
python ko/week2/lab02_heat_treatment_tradeoff.py
```

## 과제 제출 (GitHub Classroom)
- 개별 채점 과제는 LMS에 공지된 **Week 02 GitHub Classroom** 비공개 저장소에서 진행 (`classroom/week02_material_matrix/` 참고)
