# ⚙️ 생물산업기계공작법 실습 | Bioindustrial Mechanical Technology (`bio-manufacturing`)

> **Author / Rights Holder:** 전북대학교 생물산업기계공학과 유동수 (ryudongsoo@jbnu.ac.kr)

> **이중 언어 & 하이브리드 수업 운영 저장소 (Bilingual Hybrid Course Repository)**  
> 본 저장소는 한국어와 영어 두 가지 언어로 제공되며, **공개 강의·실습 배포(Public)**와 **GitHub Classroom 기반 학생별 비공개 과제 제출·자동채점(Private)**을 결합한 하이브리드 구조로 운영됩니다.  
> This repository is provided in both Korean and English, combining **Public Course & Lab Distribution** with **Private Student Submissions & Autograding via GitHub Classroom**.

---

## 🏗️ 하이브리드 수업 운영 구조 (Hybrid Workflow)

```mermaid
flowchart LR
    A["Public 메인 저장소<br/>(bio-manufacturing)"] -->|"강의자료·코드·CSV·템플릿"| B["학생 학습 & 실행"]
    A -->|"Issues YAML Form"| C["공개 Q&A · 토론 · 동료평가"]
    D["GitHub Classroom<br/>(classroom/ 템플릿)"] -->|"개인별 Private 저장소 자동 생성"| E["과제 제출 (git push / 웹 업로드)"]
    E -->|"pytest 자동채점 + 마감시각 기록"| F["성적 CSV 일괄 추출"]
```

- **공개 질문 / 토론**: [GitHub Issues](https://github.com/ryu-dongsoo/bio-manufacturing/issues/new/choose) (YAML 입력폼 — 오류 질문·DFM 토론 전용)
- **개별 채점 과제 (10%)**: GitHub Classroom 링크 배포 → 학생별 **비공개(Private)** 저장소 제출 (표절 방지 · 마감시각 자동 기록 · `pytest` 자동 검증)
- **교수자 연동 가이드**: [`classroom/README.md`](./classroom/README.md) (5분 연동 절차)

---

## 🇰🇷 한국어 (Korean)

**[📖 한국어 포트폴리오로 이동 →](./ko/README.md)**

| 주차 | 모듈 | 주제 | 실습 · 폴더 |
| :---: | :---: | :--- | :--- |
| **Week 01** | Module 1 | 2027 스마트 제조 설계 체계 & 안전·DFM 랩 | [`ko/week1/`](./ko/week1/) |
| **Week 02** | Module 1 | 공업재료와 열처리·표면처리 | [`ko/week2/`](./ko/week2/) |
| **Week 03** | Module 1 | 정밀 측정 · GD&T 기하공차 · 3D 광학스캔 | [`ko/week3/`](./ko/week3/) |
| **Week 04** | Module 2 | 주조(Casting) 공정 & 응고 역학 | [`ko/week4/`](./ko/week4/) |
| **Week 05** | Module 2 | 소성가공 I — 단조 · 압연 · 압출 · 인발 | [`ko/week5/`](./ko/week5/) |
| **Week 06** | Module 2 | 소성가공 II — 판금가공 & 플라스틱 사출성형 | [`ko/week6/`](./ko/week6/) |
| **Week 07** | Module 2 | 적층제조 (3D 프린팅) & DfAM 설계 | [`ko/week7/`](./ko/week7/) |
| **Week 08** | — | 중간고사 & 공정설계 프로젝트 킥오프 | — |
| **Week 09** | Module 3 | 절삭 이론 & 공구수명·경제성 최적화 | 순차 공개 예정 |
| **Week 10** | Module 3 | 선반(Lathe) 및 구멍가공 | 순차 공개 예정 |
| **Week 11** | Module 3 | 밀링 · 연삭 · 기어가공 | 순차 공개 예정 |
| **Week 12** | Module 3 | CNC 공작기계 · CAM & 특수가공 | 순차 공개 예정 |
| **Week 13** | Module 4 | 용접 · 기계적 체결 & 로봇 용접 자동화 | 순차 공개 예정 |
| **Week 14** | Module 4 | 2027 스마트 제조 · AI 품질검사 & 캡스톤 발표 | 순차 공개 예정 |
| **Week 15** | — | 기말고사 및 학기 총평 | — |

> 📌 **[실습 환경 설정 가이드](./ko/실습_환경_설정_가이드.md)** | 📝 **[핵심 퀴즈 & 해설 (QUIZ BANK)](./ko/QUIZ_BANK.md)** | 📄 **[보고서 양식](./templates/lab_report_template_ko.md)** | 📋 **[공정계획표 양식](./templates/process_sheet_template_ko.md)**

---

## 🇺🇸 English

**[📖 Go to English Portfolio →](./en/README.md)**

| Week | Module | Topic | Lab Folder |
| :---: | :---: | :--- | :--- |
| **Week 01** | Module 1 | 2027 Manufacturing Fundamentals, Safety & DFM Lab | [`en/week1/`](./en/week1/) |
| **Week 02** | Module 1 | Engineering Materials, Heat & Surface Treatment | [`en/week2/`](./en/week2/) |
| **Week 03** | Module 1 | Precision Metrology, GD&T & 3D Optical Scan | [`en/week3/`](./en/week3/) |
| **Week 04** | Module 2 | Casting Processes & Solidification | [`en/week4/`](./en/week4/) |
| **Week 05** | Module 2 | Bulk Forming — Forging, Rolling, Extrusion | [`en/week5/`](./en/week5/) |
| **Week 06** | Module 2 | Sheet Metal & Injection Molding | [`en/week6/`](./en/week6/) |
| **Week 07** | Module 2 | Additive Manufacturing & DfAM | [`en/week7/`](./en/week7/) |
| **Week 08** | — | Midterm Exam & Capstone Kick-off | — |
| **Week 09–14** | M3–M4 | Machining Theory, Lathe, Milling/Gears, CNC/CAM, Welding, AI Inspection | Coming soon |
| **Week 15** | — | Final Exam & Course Wrap-up | — |

> 📌 **[Lab Environment Setup Guide](./en/Lab_Environment_Setup_Guide.md)** | 📝 **[Quiz Bank](./en/QUIZ_BANK.md)** | 📄 **[Lab Report Template](./templates/lab_report_template_en.md)**

---

## 📁 Repository Structure

```text
bio-manufacturing/
├── README.md                          ← Language Selection, 15-Week Index & Hybrid Architecture
├── requirements.txt                   ← Python Dependencies (numpy, matplotlib, pandas, pytest)
├── .gitignore                         ← Ignored Cache, Temp & Large CAD/Binary Artifacts
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── config.yml                 ← Disable Blank Issues
│   │   ├── question.yml               ← Structured Q&A Issue Form
│   │   └── discussion.yml             ← Public Discussion / Peer-Review Form
│   └── workflows/
│       └── ci_verify.yml              ← Automated Python & Pytest Verification CI
├── assets/
│   ├── process_cost_params.csv        ← Week 01 Process Fixed/Variable Cost Parameters
│   └── ks_materials_db.csv            ← Week 02 Educational Reference Materials DB
├── templates/
│   ├── lab_report_template_ko.md      ← KO Lab Report (with AI Attribution & Verification)
│   ├── lab_report_template_en.md      ← EN Lab Report (with AI Attribution & Verification)
│   └── process_sheet_template_ko.md   ← Capstone Process Sheet (OP 10–40) & DFM 5-Item Form
├── classroom/                         ← GitHub Classroom Starter Kit (Private Autograding, Weeks 1–7)
│   ├── README.md                      ← 5-Minute Instructor Setup Guide
│   ├── week01_breakeven/              ← Week 01 Skeleton + pytest Autograder
│   ├── week02_material_matrix/        ← Week 02 Skeleton + pytest Autograder
│   ├── week03_tolerance_spc/          ← Week 03 Skeleton + pytest Autograder
│   ├── week04_casting_riser/          ← Week 04 Skeleton + pytest Autograder
│   ├── week05_bulk_forming/           ← Week 05 Skeleton + pytest Autograder
│   ├── week06_sheet_injection/        ← Week 06 Skeleton + pytest Autograder
│   └── week07_am_dfam/                ← Week 07 Skeleton + pytest Autograder
├── ko/                                ← Korean Content
│   ├── README.md
│   ├── 실습_환경_설정_가이드.md
│   ├── QUIZ_BANK.md
│   ├── week1/                         ← lab01_breakeven_analysis.py, lab02_dfm_checklist_scorer.py
│   └── week2/                         ← lab01_material_selection_matrix.py, lab02_heat_treatment_tradeoff.py
└── en/                                ← English Content (1:1 Parity)
    ├── README.md
    ├── Lab_Environment_Setup_Guide.md
    ├── QUIZ_BANK.md
    ├── week1/
    └── week2/
```

---

*© 2027 Bioindustrial Mechanical Technology (`생물산업기계공작법`) — Jeonbuk National University*

## 📝 변경 이력 (Changelog)
- **2026-12-24** [[유동수 (Dongsoo Ryu)](mailto:ryudongsoo@jbnu.ac.kr)] feat: 3~7주차 GitHub Classroom `pytest` 스타터 키트 5종 추가(`week03_tolerance_spc`~`week07_am_dfam`), 전 주차(`1~7주`) 제출 방식 통일 및 CI 확장
- **2026-12-24 06:02:30** [[유동수 (Dongsoo Ryu)](mailto:ryudongsoo@jbnu.ac.kr)] init: 생물산업기계공작법 하이브리드 GitHub 저장소 구축 (Classroom 키트 + 1·2주차 한·영 실습)
