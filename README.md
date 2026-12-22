# 일할 사람이 줄어든다 — 고령화·AI·이민의 노동수요 효과

노동가능인구가 줄어드는 한국에서 AI와 이민이 노동수요를 어떻게 바꾸는지, CES 생산함수로 따져 보는 연구입니다. 연구 자체와, 그 연구를 처음 오신 분도 읽을 수 있게 푼 해설을 함께 둡니다.

**해설 보기** → https://adminmrobo.github.io/aging_ai_labor_research/

---

## 세 줄 요약

1. **무엇을** — 사람이 줄 때 기계와 AI로 얼마나 메울 수 있는지를, 생산함수라는 도구 하나로 따져 봅니다.
2. **왜 중요한가** — 서구의 AI 논의는 실업을 걱정하지만, 한국은 일할 사람 자체가 모자랍니다. 질문의 방향이 다릅니다.
3. **업무에서는** — "AI 도입으로 사람을 줄여도 되나"라는 물음에, 느낌이 아니라 숫자 하나(대체탄력성)로 답하는 방법을 익힙니다.

---

## 읽는 방법 두 가지

같은 장 번호, 같은 숫자, 같은 그림입니다. 장마다 서로 건너뛸 수 있습니다.

| 방식 | 파일 | 이런 분께 |
|---|---|---|
| **친절한 기본서** | `textbook.html` | 한 장씩 차분히 정리하며 읽고 싶은 분, 수업·복습 자료로 쓰려는 분 |
| **연구소 식구들의 대화** | `dialogue.html` | 누가 묻고 답하는 흐름이 더 잘 들어오는 분 |
| **실전 연습장** | `practice/index.html` | 읽은 것을 직접 움직여 확인하고 싶은 분 |

---

## 저장소 구성

```
aging_ai_labor_research/
├─ index.html                 해설 첫 화면 (장 지도, 읽기 방식 고르기)
├─ textbook.html              친절한 기본서
├─ dialogue.html              연구소 식구들의 대화
├─ assets/site.css            공통 디자인
├─ images/                    표지·부 머리그림·캐릭터 그림
├─ docs/
│  ├─ research_protocol.md    연구 절차서 (목적·모델·데이터·전처리·한계)
│  ├─ content_plan.md         해설 제작 기획안 (사실 카드·개념정리·대본 계획)
│  └─ image_spec.md           그림 요청 명세서
├─ src/                       데이터 수집·추정 코드
├─ data/
│  ├─ raw/                    한국은행 원자료 (커밋 제외, MANIFEST만)
│  └─ processed/              통합 패널
└─ output/                    표·그림 산출물
```

---

## 지금까지 된 것과 안 된 것

| 단계 | 상태 |
|---|---|
| 연구 설계 (목적·가설·모델) | 완료 |
| 노동수요함수 도출 | 완료 — 2026-12 수식 오류 1건 정정 |
| 데이터 목록 확정 | 완료 (한국은행 11종 + 외부 4종) |
| 데이터 수집 | **진행 중** |
| 전처리·추정 | 미착수 |
| 해설 1~4부 (0~20장) | 완료 |
| 실전 연습장 | 완료 |
| 해설 5부 (결과) | 데이터 확보 후 |

> **주의** 이 저장소의 어떤 문서에도 추정 결과 수치는 들어 있지 않습니다. 과거 작업 메모에 나온 숫자(대체탄력성 1.034 등)는 모델 구조가 작동하는지 확인하려고 난수로 돌려 본 값이며, 폐기 대상입니다. 자세한 목록은 `docs/research_protocol.md`의 주석 [N1]에 있습니다.

---

## 재현하기

```bash
python src/01_parse_ecos.py      # 원자료 → 변수별 시리즈
python src/02_build_panel.py     # 시리즈 → data/processed/panel_monthly.csv
python src/03_diagnostics.py     # 기술통계·결측·단위근
python src/04_estimate_ces.py    # 대체탄력성 추정
python src/05_robustness.py      # 강건성 검증
```

환경과 난수 시드는 `docs/research_protocol.md` §2.7에 적어 두었습니다.

---

글 · 안상선 ([소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · (주)M-Robo 대표
캐릭터 그림: [Fruit Fly Lab · Expression Library](https://adminmrobo.github.io/fruitfly-lab-expressions/)
