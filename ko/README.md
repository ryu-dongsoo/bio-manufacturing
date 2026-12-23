# ⚙️ 생물산업기계공작법 — 한국어 강의 및 실습 포트폴리오

> **Author / Rights Holder:** 전북대학교 생물산업기계공학과 유동수 (ryudongsoo@jbnu.ac.kr)

[🔙 메인 (언어 선택)](../README.md) | [🇺🇸 English Version](../en/README.md)

---

## 📋 과목 정보

| 항목 | 내용 |
| :--- | :--- |
| **교과목명** | 생물산업기계공작법 (*Bioindustrial Mechanical Technology*) |
| **학기 / 대상** | 2027학년도 1학기 / 전북대학교 생물산업기계공학과 3학년 (전공선택, 3학점) |
| **시간 구성** | 주당 3시간 (이론 2H + 디지털 제조·DFM 실습 1H) |
| **주교재** | Serope Kalpakjian · Steven R. Schmid 저, 김주한 외 공역, 『기계공작법』 (제8판), 퍼스트북 (2023, ISBN `9789813350137`) |
| **담당 강사** | 유동수 (`ryudongsoo@jbnu.ac.kr` / 농생대 4호관 311호) |

---

## 📌 학습 지원 및 제출 가이드

- 🛠️ **[실습 환경 설정 가이드](./실습_환경_설정_가이드.md)** — Python, VS Code, Git, GitHub Classroom 제출 3단계, FreeCAD·OrcaSlicer 설정
- 📝 **[주차별 핵심 퀴즈 & 해설 (QUIZ BANK)](./QUIZ_BANK.md)** — 1~7주차 정량·개념 핵심 문항
- 📄 **[실습 보고서 양식](../templates/lab_report_template_ko.md)** · **[캡스톤 공정계획표 양식](../templates/process_sheet_template_ko.md)**
- 💬 **[공개 Q&A · 토론 게시판 (GitHub Issues)](https://github.com/ryu-dongsoo/bio-manufacturing/issues/new/choose)**
- 🎓 **개별 채점 과제**: LMS 공지의 GitHub Classroom 초대 링크로 **개인 비공개 저장소** 제출 ([교수자 연동 가이드](../classroom/README.md))

---

## 📚 주차별 실습 목록

| 주차 | 주제 | 실습 스크립트 | 폴더 |
| :---: | :--- | :--- | :--- |
| **1주차** | 제조공학 개요 · 공정 선정 · 안전·DFM | `lab01` 손익분기점 분석 · `lab02` DFM 5문항 정량 평가 | [`week1/`](./week1/) |
| **2주차** | 공업재료와 열처리·표면처리 | `lab01` 재료 선정 비교표/레이더 · `lab02` 열처리 상충 곡선 | [`week2/`](./week2/) |
| **3주차** | 정밀 측정 · GD&T 기하공차 · 3D 광학스캔 | `lab01` 끼워맞춤·공차 누적(`Worst-Case`/`RSS`) · `lab02` 3D 스캔 `Cp`/`Cpk` | [`week3/`](./week3/) |
| **4주차** | 주조(Casting) 공정 & 응고 역학 | `lab01` Chvorinov 응고시간·라이저 설계 · `lab02` 주조 공법 선정 평가표 | [`week4/`](./week4/) |
| **5주차** | 소성가공 I — 단조·압연·압출·인발 | `lab01` SM45C 단조 하중·동력 · `lab02` Al 6061 압출·압연 하중 | [`week5/`](./week5/) |
| **6주차** | 소성가공 II — 판금가공 & 사출성형 | `lab01` 굽힘 전개길이·스프링백 보정 · `lab02` 사출 형체력·DFM 점검표 | [`week6/`](./week6/) |
| **7주차** | 적층제조(3D 프린팅) & DfAM 설계 | `lab01` 적층 방향·소재 원가 비교 · `lab02` DfAM 6항목 설계 검토표 | [`week7/`](./week7/) |
| **9~14주차** | 절삭이론·선반·밀링·CNC/CAM·용접·자동검사 | 학기 진행에 따라 순차 공개 | 공개 예정 |

---

## 📝 변경 이력 (Changelog)
- **2026-12-24** [[유동수 (Dongsoo Ryu)](mailto:ryudongsoo@jbnu.ac.kr)] feat: 3~7주차 한·영 실습 20종·PNG 20장·3주차 모의 데이터 추가 및 금기어(`매트릭스`·`패러다임` 등) 정화
- **2026-12-24 06:02:30** [[유동수 (Dongsoo Ryu)](mailto:ryudongsoo@jbnu.ac.kr)] init: 생물산업기계공작법 하이브리드 GitHub 저장소 구축 (Classroom 키트 + 1·2주차 한·영 실습)
