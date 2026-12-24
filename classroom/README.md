# 🎓 GitHub Classroom 교수자 5분 연동 가이드

> **Author / Rights Holder:** 전북대학교 생물산업기계공학과 유동수 (ryudongsoo@jbnu.ac.kr)

본 폴더(`classroom/`)는 **공개 메인 저장소(`bio-manufacturing`)**와 함께 사용하는 **학생별 비공개(Private) 과제 제출 · `pytest` 자동채점 키트**입니다.

---

## 1. 초기 1회 설정 (약 5분)

1. **GitHub Education 교원 인증 (무료)**
   - [GitHub Education](https://education.github.com/teachers) 접속 → 전북대 이메일(`ryudongsoo@jbnu.ac.kr`)로 교원 혜택 신청
2. **Classroom 생성**
   - [classroom.github.com](https://classroom.github.com/) 접속 → `New classroom` 클릭
   - 이름 예시: **`JBNU-BioMfg-2027-1`**
   - 수강생 명단(`Roster`): LMS 출석부에서 추출한 **`학번_이름`** 목록 업로드 (선택 시 제출 집계 CSV에 학번 자동 매칭)
3. **주차별 템플릿 저장소 생성**
   - 각 과제 폴더(`week01_breakeven/`, `week02_material_matrix/`)를 별도의 **Template repository**로 올리거나 조직(Organization) 내 Private 템플릿 저장소로 지정
   - *(권장: 모범답안은 Private 템플릿에도 넣지 않고, 학생 배포본에는 `assignment.py` 스켈레톤 + `tests/`만 포함)*

---

## 2. 과제(Assignment) 생성 및 자동채점(`pytest`) 설정

1. Classroom 대시보드 → `New assignment`
   - 제목 예시: `Week01-Breakeven-Analysis` / `Week02-Material-Matrix`
   - 저장소 공개 범위: **Private (필수 — 타 학생 답안 복사 방지)**
   - 마감 시각(Deadline): 예) `2027-03-11 23:59 KST`
   - Starter code: 해당 주차 템플릿 저장소 선택
2. **Autograding test 추가 (`Run command`)**:
   - Setup command: `pip install pytest numpy`
   - Test command (`Week 01`~`Week 07`): `pytest tests/test_week0X.py -q` (각 폴더명 기준)
   - Points: `10` (보고서·AI 검증 메모는 별도 정성 평가)
3. 생성된 **초대 링크(Invite Link)**를 전북대 LMS 공지사항 또는 각 주차 `README.md`에 배포

---

## 3. 수거 및 성적 일괄 추출

- 학생이 링크 클릭 → 개인 Private 저장소 자동 생성 → `assignment.py` 완성 & `SUBMISSION_REPORT.md` 작성 → `git push` (또는 GitHub 웹 업로드)
- 마감 후 Classroom 대시보드 → **`Download grades (CSV)`** 클릭 → **제출 시각, 마감 준수 여부, `pytest` 통과 점수** 일괄 확보

---

## 4. 포함된 스타터 과제 목록

| 폴더 | 주차 | 자동채점 검증 항목 (`pytest`) |
| :--- | :---: | :--- |
| [`week01_breakeven/`](./week01_breakeven/) | 1주차 | `unit_cost`, `breakeven_qty`, `best_process` (AM·CNC·MOLD 손익분기) |
| [`week02_material_matrix/`](./week02_material_matrix/) | 2주차 | 가중치 합 검증(`ValueError`), 역방향 정규화(`1~5점`), 가중합 1위 선정 |
| [`week03_tolerance_spc/`](./week03_tolerance_spc/) | 3주차 | `worst_case_band`, `rss_band`, `process_capability` (`Cp`/`Cpk`) |
| [`week04_casting_riser/`](./week04_casting_riser/) | 4주차 | `chvorinov_time`, `cylinder_riser_diameter`, `casting_yield` |
| [`week05_bulk_forming/`](./week05_bulk_forming/) | 5주차 | `true_strain`, `slab_forging_factor`, `max_rolling_draft`, `extrusion_pressure_mpa` |
| [`week06_sheet_injection/`](./week06_sheet_injection/) | 6주차 | `bend_allowance`, `flat_pattern_length`, `clamping_force_ton` |
| [`week07_am_dfam/`](./week07_am_dfam/) | 7주차 | `pbf_energy_density`, `am_unit_cost`, `dfam_audit_pass` |
