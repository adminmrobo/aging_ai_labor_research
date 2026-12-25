**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 일할 사람이 줄어든다 — 고령화·AI·이민의 노동수요 효과

노동가능인구가 줄어드는 한국에서 AI와 이민이 노동수요를 어떻게 바꾸는지, CES 생산함수로 따져 보는 연구입니다. 연구 자체와, 그 연구를 처음 오신 분도 읽을 수 있게 푼 해설을 함께 둡니다.

**해설 보기** → https://adminmrobo.github.io/aging_ai_labor_research/

---

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/aging_ai_labor_research/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/aging_ai_labor_research/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/aging_ai_labor_research/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/aging_ai_labor_research/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/aging_ai_labor_research/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/aging_ai_labor_research/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/aging_ai_labor_research/index.vi.html) |
<!-- /i18n:langtable -->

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
│  ├─ data_download_list.md   데이터 수집 목록 (ECOS 11종, 순위·세부 항목)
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

---

<a id="en"></a>

# Fewer people to work — the labor-demand effects of aging, AI, and immigration

A study examining, with a CES production function, how AI and immigration change labor demand in Korea, where the working-age population is shrinking. The research itself and a commentary that explains it for first-time readers are presented together.

**View the commentary** → https://adminmrobo.github.io/aging_ai_labor_research/index.en.html

---

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: when you first visit the Korean page, if your browser language is supported, you are moved to that language edition. If you enter through a translated URL, it opens as is.
- Appending `?lang=en` to the address opens that language directly.
- Language files follow the pattern `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View directly |
|---|---|---|
| 한국어 | `index.html` | [View directly](https://adminmrobo.github.io/aging_ai_labor_research/index.html) |
| English | `index.en.html` | [View directly](https://adminmrobo.github.io/aging_ai_labor_research/index.en.html) |
| 中文 | `index.zh.html` | [View directly](https://adminmrobo.github.io/aging_ai_labor_research/index.zh.html) |
| 日本語 | `index.ja.html` | [View directly](https://adminmrobo.github.io/aging_ai_labor_research/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View directly](https://adminmrobo.github.io/aging_ai_labor_research/index.uz.html) |
| Русский | `index.ru.html` | [View directly](https://adminmrobo.github.io/aging_ai_labor_research/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View directly](https://adminmrobo.github.io/aging_ai_labor_research/index.vi.html) |
<!-- /i18n:langtable -->

## Three-line summary

1. **What** — Using a single tool, the production function, we examine how far machines and AI can fill in as people decline.
2. **Why it matters** — Western AI debates worry about unemployment, while Korea simply lacks people to work. The question points in a different direction.
3. **In practice** — You learn to answer "Can we cut staff by introducing AI?" not with a feeling but with one number (the elasticity of substitution).

---

## Two ways to read

Same chapter numbers, same numbers, same figures. You can skip between chapters.

| Style | Files | For whom |
|---|---|---|
| **A friendly primer** | `textbook.html` | For readers who want to go through one chapter at a time, or who plan to use it for teaching and review |
| **Dialogue among the lab members** | `dialogue.html` | For readers who follow better when someone asks and someone answers |
| **A hands-on workbook** | `practice/index.html` | For readers who want to move the pieces themselves and check what they've read |

---

## Repository layout

```
aging_ai_labor_research/
├─ index.html                 해설 첫 화면 (장 지도, 읽기 방식 고르기)
├─ textbook.html              친절한 기본서
├─ dialogue.html              연구소 식구들의 대화
├─ assets/site.css            공통 디자인
├─ images/                    표지·부 머리그림·캐릭터 그림
├─ docs/
│  ├─ research_protocol.md    연구 절차서 (목적·모델·데이터·전처리·한계)
│  ├─ data_download_list.md   데이터 수집 목록 (ECOS 11종, 순위·세부 항목)
│  ├─ content_plan.md         해설 제작 기획안 (사실 카드·개념정리·대본 계획)
│  └─ image_spec.md           그림 요청 명세서
├─ src/                       데이터 수집·추정 코드
├─ data/
│  ├─ raw/                    한국은행 원자료 (커밋 제외, MANIFEST만)
│  └─ processed/              통합 패널
└─ output/                    표·그림 산출물
```

---

## What's done and what isn't

| Stage | Status |
|---|---|
| Research design (aim, hypotheses, model) | Done |
| Derivation of the labor demand function | Done — 1 formula error corrected in 2026-12 |
| Data list finalized | Done (11 Bank of Korea series + 4 external) |
| Data collection | **In progress** |
| Preprocessing and estimation | Not started |
| Commentary Parts 1–4 (Chapters 0–20) | Done |
| Hands-on workbook | Done |
| Commentary Part 5 (results) | After data is secured |

> **Note** None of the documents in this repository contain estimation result figures. The numbers that appeared in earlier working notes (such as the elasticity of substitution of 1.034) are values from random-number runs made only to check that the model structure works, and they are to be discarded. See the full list in note [N1] of `docs/research_protocol.md`.

---

## Reproducing

```bash
python src/01_parse_ecos.py      # 원자료 → 변수별 시리즈
python src/02_build_panel.py     # 시리즈 → data/processed/panel_monthly.csv
python src/03_diagnostics.py     # 기술통계·결측·단위근
python src/04_estimate_ces.py    # 대체탄력성 추정
python src/05_robustness.py      # 강건성 검증
```

The environment and random seed are recorded in `docs/research_protocol.md` §2.7.

---

Written by Ahn Sangsun ([About](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · CEO, M-Robo Inc.
Character illustrations: [Fruit Fly Lab · Expression Library](https://adminmrobo.github.io/fruitfly-lab-expressions/)

---

<a id="zh"></a>

# 工作的人会减少 —— 老龄化、AI与移民对劳动需求的影响

这是一项用CES生产函数来分析，在劳动适龄人口减少的韩国，AI与移民如何改变劳动需求的研究。本页同时收录研究本身，以及为初次接触此研究的读者写的解说。

**查看解说** → https://adminmrobo.github.io/aging_ai_labor_research/index.zh.html

---

## 语言

本系列提供韩文原版与6种外语版本。

- 选择方法：在页面最上方菜单的🌐语言选择框，或右下角的🌐横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是受支持的语言，会切换到该语言版。通过译文版网址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的命名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/aging_ai_labor_research/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/aging_ai_labor_research/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/aging_ai_labor_research/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/aging_ai_labor_research/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/aging_ai_labor_research/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/aging_ai_labor_research/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/aging_ai_labor_research/index.vi.html) |
<!-- /i18n:langtable -->

## 三句话总结

1. **研究什么** ——当人口减少时，机器与AI能在多大程度上替代劳动，用生产函数这一工具来分析。
2. **为什么重要** ——西方的AI讨论担心失业，而韩国则是连工作的人都不够。问题的方向不同。
3. **在工作中** ——学习如何用一个数字（替代弹性）来回答“引入AI后裁减人员可以吗”这个问题，而不是凭感觉。

---

## 两种阅读方式

同样的章节编号、同样的数字、同样的图。每章都可以跳着读。

| 方式 | 文件 | 适合哪些人 |
|---|---|---|
| **亲切的基础教材** | `textbook.html` | 想一章一章仔细整理阅读的人，以及想用于授课或复习资料的人 |
| **研究所成员的对话** | `dialogue.html` | 更容易跟随一问一答的流程来理解的人 |
| **实战练习台** | `practice/index.html` | 想亲手操作、验证所读内容的人 |

---

## 仓库结构

```
aging_ai_labor_research/
├─ index.html                 해설 첫 화면 (장 지도, 읽기 방식 고르기)
├─ textbook.html              친절한 기본서
├─ dialogue.html              연구소 식구들의 대화
├─ assets/site.css            공통 디자인
├─ images/                    표지·부 머리그림·캐릭터 그림
├─ docs/
│  ├─ research_protocol.md    연구 절차서 (목적·모델·데이터·전처리·한계)
│  ├─ data_download_list.md   데이터 수집 목록 (ECOS 11종, 순위·세부 항목)
│  ├─ content_plan.md         해설 제작 기획안 (사실 카드·개념정리·대본 계획)
│  └─ image_spec.md           그림 요청 명세서
├─ src/                       데이터 수집·추정 코드
├─ data/
│  ├─ raw/                    한국은행 원자료 (커밋 제외, MANIFEST만)
│  └─ processed/              통합 패널
└─ output/                    표·그림 산출물
```

---

## 目前已完成与未完成的部分

| 阶段 | 状态 |
|---|---|
| 研究设计（目的·假设·模型） | 完成 |
| 劳动需求函数推导 | 完成 —— 2026-12 修正了 1 处公式错误 |
| 确定数据清单 | 完成（韩国银行11种 + 外部4种） |
| 数据收集 | **进行中** |
| 预处理·估计 | 未开始 |
| 解说第1~4部（第0~20章） | 完成 |
| 实战练习台 | 完成 |
| 解说第5部（结果） | 数据获取后 |

> **注意** 本仓库的任何文档中都不包含估计结果的数值。过去工作备忘中出现的数字（替代弹性 1.034 等）只是为了确认模型结构能否运转而用随机数跑出来的值，属于应废弃之列。详细清单见 `docs/research_protocol.md` 中的注释 [N1]。

---

## 如何复现

```bash
python src/01_parse_ecos.py      # 원자료 → 변수별 시리즈
python src/02_build_panel.py     # 시리즈 → data/processed/panel_monthly.csv
python src/03_diagnostics.py     # 기술통계·결측·단위근
python src/04_estimate_ces.py    # 대체탄력성 추정
python src/05_robustness.py      # 강건성 검증
```

环境与随机种子记录在 `docs/research_protocol.md` §2.7 中。

---

撰文 · 安相善（[简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · M-Robo 公司 CEO
角色插图：[Fruit Fly Lab · Expression Library](https://adminmrobo.github.io/fruitfly-lab-expressions/)

---

<a id="ja"></a>

# 働く人が減る — 高齢化・AI・移民の労働需要への効果

労働可能人口が減っていく韓国で、AIと移民が労働需要をどう変えるかを、CES生産関数で検討する研究です。研究そのものと、この研究を初めて読む方にも読めるよう噛み砕いた解説を併せて置いています。

**解説を見る** → https://adminmrobo.github.io/aging_ai_labor_research/index.ja.html

---

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部メニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であれば、その言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/aging_ai_labor_research/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/aging_ai_labor_research/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/aging_ai_labor_research/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/aging_ai_labor_research/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/aging_ai_labor_research/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/aging_ai_labor_research/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/aging_ai_labor_research/index.vi.html) |
<!-- /i18n:langtable -->

## 三行要約

1. **何を** — 人が減ったとき、機械とAIでどれだけ埋められるかを、生産関数という道具一つで検討します。
2. **なぜ重要か** — 欧米のAI論議は失業を心配しますが、韓国は働く人そのものが足りません。問いの向きが違います。
3. **業務では** — 「AI導入で人を減らしてよいか」という問いに、勘ではなく数字一つ（代替弾力性）で答える方法を身につけます。

---

## 読み方は二通り

同じ章番号、同じ数字、同じ図です。章ごとに読み飛ばしても構いません。

| 方式 | ファイル | こんな方に |
|---|---|---|
| **親切な基本書** | `textbook.html` | 一章ずつ丁寧に整理しながら読みたい方、授業・復習の教材にしたい方 |
| **研究所メンバーの対話** | `dialogue.html` | 誰かが問い答える流れのほうが頭に入りやすい方 |
| **実践の練習帳** | `practice/index.html` | 読んだことを自分の手で動かして確かめたい方 |

---

## リポジトリの構成

```
aging_ai_labor_research/
├─ index.html                 해설 첫 화면 (장 지도, 읽기 방식 고르기)
├─ textbook.html              친절한 기본서
├─ dialogue.html              연구소 식구들의 대화
├─ assets/site.css            공통 디자인
├─ images/                    표지·부 머리그림·캐릭터 그림
├─ docs/
│  ├─ research_protocol.md    연구 절차서 (목적·모델·데이터·전처리·한계)
│  ├─ data_download_list.md   데이터 수집 목록 (ECOS 11종, 순위·세부 항목)
│  ├─ content_plan.md         해설 제작 기획안 (사실 카드·개념정리·대본 계획)
│  └─ image_spec.md           그림 요청 명세서
├─ src/                       데이터 수집·추정 코드
├─ data/
│  ├─ raw/                    한국은행 원자료 (커밋 제외, MANIFEST만)
│  └─ processed/              통합 패널
└─ output/                    표·그림 산출물
```

---

## これまでにできたことと、まだできていないこと

| 段階 | 状態 |
|---|---|
| 研究設計（目的・仮説・モデル） | 完了 |
| 労働需要関数の導出 | 完了 — 2026-12 数式の誤り1件を訂正 |
| データ一覧の確定 | 完了（韓国銀行11種 + 外部4種） |
| データ収集 | **進行中** |
| 前処理・推定 | 未着手 |
| 解説 第1〜4部（0〜20章） | 完了 |
| 実践の練習帳 | 完了 |
| 解説 第5部（結果） | データ確保後 |

> **注意** このリポジトリのどの文書にも、推定結果の数値は含まれていません。過去の作業メモに出てくる数字(代替の弾力性 1.034 など)は、モデルの構造が動くかどうかを確かめるために乱数で回した値で、破棄の対象です。詳しい一覧は `docs/research_protocol.md` の注 [N1] にあります。

---

## 再現するには

```bash
python src/01_parse_ecos.py      # 원자료 → 변수별 시리즈
python src/02_build_panel.py     # 시리즈 → data/processed/panel_monthly.csv
python src/03_diagnostics.py     # 기술통계·결측·단위근
python src/04_estimate_ces.py    # 대체탄력성 추정
python src/05_robustness.py      # 강건성 검증
```

環境と乱数シードは `docs/research_protocol.md` §2.7 に記してあります。

---

執筆 · 安尚善（[紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)） · (株)M-Robo 代表
キャラクター画像：[Fruit Fly Lab · Expression Library](https://adminmrobo.github.io/fruitfly-lab-expressions/)

---

<a id="uz"></a>

# Ishlaydigan odamlar kamayadi — qarish, AI va immigratsiyaning mehnat talabiga ta'siri

Mehnatga layoqatli aholi kamayayotgan Koreyada AI va immigratsiya mehnat talabini qanday o'zgartirishini CES ishlab chiqarish funksiyasi bilan tahlil qiluvchi tadqiqot. Tadqiqotning o'zi va uni birinchi marta ko'rayotganlar ham tushunishi uchun soddalashtirilgan izoh birga berilgan.

**Izohni ko'rish** → https://adminmrobo.github.io/aging_ai_labor_research/index.uz.html

---

## Til

Bu seriyani koreys tilidagi asl nusxada va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovidan yoki pastki o'ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o'tish: koreys tilidagi sahifaga birinchi marta kirganda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tildagi nusxaga o'tiladi. Tarjima manzili orqali kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda to'g'ridan-to'g'ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To'g'ridan-to'g'ri ko'rish |
|---|---|---|
| 한국어 | `index.html` | [To'g'ridan-to'g'ri ko'rish](https://adminmrobo.github.io/aging_ai_labor_research/index.html) |
| English | `index.en.html` | [To'g'ridan-to'g'ri ko'rish](https://adminmrobo.github.io/aging_ai_labor_research/index.en.html) |
| 中文 | `index.zh.html` | [To'g'ridan-to'g'ri ko'rish](https://adminmrobo.github.io/aging_ai_labor_research/index.zh.html) |
| 日本語 | `index.ja.html` | [To'g'ridan-to'g'ri ko'rish](https://adminmrobo.github.io/aging_ai_labor_research/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [To'g'ridan-to'g'ri ko'rish](https://adminmrobo.github.io/aging_ai_labor_research/index.uz.html) |
| Русский | `index.ru.html` | [To'g'ridan-to'g'ri ko'rish](https://adminmrobo.github.io/aging_ai_labor_research/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [To'g'ridan-to'g'ri ko'rish](https://adminmrobo.github.io/aging_ai_labor_research/index.vi.html) |
<!-- /i18n:langtable -->

## Uch qatorli xulosa

1. **Nima haqida** — odamlar kamayganda ularni mashina va AI bilan qanchalik almashtirish mumkinligini bitta vosita — ishlab chiqarish funksiyasi bilan hisoblaymiz.
2. **Nega muhim** — G'arbda AI muhokamasi ishsizlikdan qo'rqadi, Koreyada esa ishlaydigan odamning o'zi yetishmaydi. Savolning yo'nalishi boshqacha.
3. **Ishda** — "AI joriy etilsa odamlarni kamaytirsa bo'ladimi" degan savolga his-tuyg'u bilan emas, bitta raqam (almashinuv elastikligi) bilan javob berish usulini o'rganasiz.

---

## O'qish usullari ikki xil

Bir xil bob raqamlari, bir xil raqamlar va rasmlar. Boblarni bir-biridan o'tib ketish mumkin.

| Usul | Fayllar | Kimlarga mos |
|---|---|---|
| **Sodda darslik** | `textbook.html` | Har bobni sekin, tartib bilan o'qimoqchi bo'lganlar, dars yoki takrorlash uchun foydalanmoqchilar |
| **Tadqiqot markazi xodimlarining suhbati** | `dialogue.html` | Kimdir savol berib, kimdir javob berishi orqali oqim yaxshiroq kiradigan kishilar |
| **Amaliy mashq maydoni** | `practice/index.html` | O'qiganlarini o'zi harakatga keltirib tekshirmoqchi bo'lganlar |

---

## Omborning tuzilishi

```
aging_ai_labor_research/
├─ index.html                 해설 첫 화면 (장 지도, 읽기 방식 고르기)
├─ textbook.html              친절한 기본서
├─ dialogue.html              연구소 식구들의 대화
├─ assets/site.css            공통 디자인
├─ images/                    표지·부 머리그림·캐릭터 그림
├─ docs/
│  ├─ research_protocol.md    연구 절차서 (목적·모델·데이터·전처리·한계)
│  ├─ data_download_list.md   데이터 수집 목록 (ECOS 11종, 순위·세부 항목)
│  ├─ content_plan.md         해설 제작 기획안 (사실 카드·개념정리·대본 계획)
│  └─ image_spec.md           그림 요청 명세서
├─ src/                       데이터 수집·추정 코드
├─ data/
│  ├─ raw/                    한국은행 원자료 (커밋 제외, MANIFEST만)
│  └─ processed/              통합 패널
└─ output/                    표·그림 산출물
```

---

## Hozirgacha nima bajarildi va nima bajarilmadi

| Bosqich | Holati |
|---|---|
| Tadqiqot loyihasi (maqsad, gipoteza, model) | Tugallangan |
| Mehnat talabi funksiyasini chiqarish | Tugallangan — 2026-12da formula xatosi 1 ta tuzatildi |
| Ma'lumotlar ro'yxatini belgilash | Tugallangan (Koreya banki 11 tur + tashqi 4 tur) |
| Ma'lumot yig'ish | **Davom etmoqda** |
| Oldindan ishlov va baholash | Boshlanmagan |
| Izoh 1–4 qismlar (0–20-boblar) | Tugallangan |
| Amaliy mashq daftari | Tugallangan |
| Izoh 5-qism (natijalar) | Ma'lumot olingach |

> **Diqqat** Bu repozitoriydagi hech bir hujjatda baholash natijalari raqamlari yoʻq. Oldingi ish yozuvlarida uchraydigan raqamlar (almashtirish elastikligi 1.034 va boshqalar) modelning tuzilmasi ishlayotganini tekshirish uchun tasodifiy sonlar bilan yurgizilgan qiymatlar boʻlib, bekor qilinadi. Batafsil roʻyxat `docs/research_protocol.md` faylidagi [N1] izohida keltirilgan.

---

## Qayta takrorlash

```bash
python src/01_parse_ecos.py      # 원자료 → 변수별 시리즈
python src/02_build_panel.py     # 시리즈 → data/processed/panel_monthly.csv
python src/03_diagnostics.py     # 기술통계·결측·단위근
python src/04_estimate_ces.py    # 대체탄력성 추정
python src/05_robustness.py      # 강건성 검증
```

Muhit va tasodifiy son urug'i `docs/research_protocol.md` §2.7 da yozilgan.

---

Muallif · Ahn Sangsun ([tanishtiruv](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · M-Robo kompaniyasi rahbari
Personaj rasmi: [Fruit Fly Lab · Expression Library](https://adminmrobo.github.io/fruitfly-lab-expressions/)

---

<a id="ru"></a>

# Работников становится меньше — эффект старения, ИИ и иммиграции на спрос на труд

Исследование о том, как ИИ и иммиграция меняют спрос на труд в Корее, где трудоспособное население сокращается, с использованием производственной функции CES. Здесь представлены само исследование и разбор, написанный так, чтобы его могли прочитать и новички.

**Смотреть разбор** → https://adminmrobo.github.io/aging_ai_labor_research/index.ru.html

---

## Язык

Эту серию можно читать на корейском оригинале и на 6 переводах.

- Выбрать можно в верхнем меню, в поле выбора языка 🌐, или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается перевод на этом языке. Если вы зашли по адресу перевода, он открывается сразу.
- Чтобы сразу открыть нужный язык, допишите к адресу что-то вроде `?lang=en`.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/aging_ai_labor_research/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/aging_ai_labor_research/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/aging_ai_labor_research/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/aging_ai_labor_research/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/aging_ai_labor_research/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/aging_ai_labor_research/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/aging_ai_labor_research/index.vi.html) |
<!-- /i18n:langtable -->

## Краткое резюме в трёх строках

1. **Что** — с помощью одного инструмента, производственной функции, оценивается, насколько машины и ИИ могут заменить уменьшающуюся рабочую силу.
2. **Почему это важно** — на Западе дискуссия об ИИ касается безработицы, а в Корее не хватает самих работников. Вопрос задан иначе.
3. **В работе** — вы научитесь отвечать на вопрос «можно ли сокращать людей при внедрении ИИ?» не на основе ощущений, а с помощью одного числа (эластичности замещения).

---

## Два способа чтения

Номера глав, числа и рисунки одинаковы. Главы можно читать в любом порядке.

| Формат | Файлы | Для кого это |
|---|---|---|
| **Понятное руководство** | `textbook.html` | Для тех, кто хочет читать по одной главе за раз, и тех, кто готовит материалы для занятий или повторения |
| **Диалоги сотрудников лаборатории** | `dialogue.html` | Для тех, кому лучше воспринимаются вопросы и ответы |
| **Практикум** | `practice/index.html` | Для тех, кто хочет сам проверить прочитанное на практике |

---

## Структура репозитория

```
aging_ai_labor_research/
├─ index.html                 해설 첫 화면 (장 지도, 읽기 방식 고르기)
├─ textbook.html              친절한 기본서
├─ dialogue.html              연구소 식구들의 대화
├─ assets/site.css            공통 디자인
├─ images/                    표지·부 머리그림·캐릭터 그림
├─ docs/
│  ├─ research_protocol.md    연구 절차서 (목적·모델·데이터·전처리·한계)
│  ├─ data_download_list.md   데이터 수집 목록 (ECOS 11종, 순위·세부 항목)
│  ├─ content_plan.md         해설 제작 기획안 (사실 카드·개념정리·대본 계획)
│  └─ image_spec.md           그림 요청 명세서
├─ src/                       데이터 수집·추정 코드
├─ data/
│  ├─ raw/                    한국은행 원자료 (커밋 제외, MANIFEST만)
│  └─ processed/              통합 패널
└─ output/                    표·그림 산출물
```

---

## Что уже сделано, а что нет

| Этап | Статус |
|---|---|
| Дизайн исследования (цели, гипотезы, модель) | Завершено |
| Вывод функции спроса на труд | Завершено — исправлена 1 ошибка в формуле (2026-12) |
| Утверждён список данных | Завершено (11 наборов Банка Кореи + 4 внешних) |
| Сбор данных | **В процессе** |
| Предобработка и оценивание | Не начато |
| Разбор, части 1–4 (главы 0–20) | Завершено |
| Практикум | Завершено |
| Разбор, часть 5 (результаты) | После получения данных |

> **Внимание** Ни в одном документе этого репозитория нет числовых результатов оценки. Числа из прежних рабочих заметок (эластичность замещения 1.034 и т. д.) получены на случайных числах, чтобы проверить, работает ли структура модели, и подлежат удалению. Подробный список приведён в примечании [N1] в `docs/research_protocol.md`.

---

## Как воспроизвести

```bash
python src/01_parse_ecos.py      # 원자료 → 변수별 시리즈
python src/02_build_panel.py     # 시리즈 → data/processed/panel_monthly.csv
python src/03_diagnostics.py     # 기술통계·결측·단위근
python src/04_estimate_ces.py    # 대체탄력성 추정
python src/05_robustness.py      # 강건성 검증
```

Версии окружения и зерно генератора случайных чисел записаны в `docs/research_protocol.md`, §2.7.

---

Автор: Ан Сансон ([о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · генеральный директор M-Robo
Иллюстрации персонажей: [Fruit Fly Lab · Expression Library](https://adminmrobo.github.io/fruitfly-lab-expressions/)

---

<a id="vi"></a>

# Số người lao động sẽ giảm — tác động của già hóa, AI và nhập cư lên cầu lao động

Nghiên cứu này dùng hàm sản xuất CES để xem AI và nhập cư thay đổi cầu lao động như thế nào ở Hàn Quốc, khi dân số trong độ tuổi lao động đang giảm. Nghiên cứu được trình bày cùng với phần giải thích để người mới cũng có thể đọc.

**Xem phần giải thích** → https://adminmrobo.github.io/aging_ai_labor_research/index.vi.html

---

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: Chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang, hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/aging_ai_labor_research/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/aging_ai_labor_research/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/aging_ai_labor_research/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/aging_ai_labor_research/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/aging_ai_labor_research/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/aging_ai_labor_research/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/aging_ai_labor_research/index.vi.html) |
<!-- /i18n:langtable -->

## Tóm tắt ba dòng

1. **Nghiên cứu gì** — Dùng một công cụ là hàm sản xuất để xem khi số người giảm thì máy móc và AI có thể bù đắp được bao nhiêu.
2. **Vì sao quan trọng** — Tranh luận về AI ở phương Tây lo ngại thất nghiệp, còn Hàn Quốc thì thiếu chính người lao động. Hướng câu hỏi khác nhau.
3. **Trong công việc** — Học cách trả lời câu hỏi "Dùng AI thay người có được không?" bằng một con số (độ co giãn thay thế), chứ không phải bằng cảm tính.

---

## Hai cách đọc

Cùng số chương, cùng con số, cùng hình. Có thể bỏ qua từng chương.

| Cách đọc | Tệp | Dành cho ai |
|---|---|---|
| **Sách hướng dẫn dễ hiểu** | `textbook.html` | Người muốn đọc và tóm tắt từng chương một cách bình tĩnh, hoặc muốn dùng làm tài liệu giảng dạy, ôn tập. |
| **Hội thoại giữa các thành viên viện nghiên cứu** | `dialogue.html` | Người thấy dễ tiếp thu hơn khi theo dõi một mạch hỏi và đáp. |
| **Sân tập thực hành** | `practice/index.html` | Người muốn tự tay thao tác để kiểm chứng những gì đã đọc. |

---

## Cấu trúc kho lưu trữ

```
aging_ai_labor_research/
├─ index.html                 해설 첫 화면 (장 지도, 읽기 방식 고르기)
├─ textbook.html              친절한 기본서
├─ dialogue.html              연구소 식구들의 대화
├─ assets/site.css            공통 디자인
├─ images/                    표지·부 머리그림·캐릭터 그림
├─ docs/
│  ├─ research_protocol.md    연구 절차서 (목적·모델·데이터·전처리·한계)
│  ├─ data_download_list.md   데이터 수집 목록 (ECOS 11종, 순위·세부 항목)
│  ├─ content_plan.md         해설 제작 기획안 (사실 카드·개념정리·대본 계획)
│  └─ image_spec.md           그림 요청 명세서
├─ src/                       데이터 수집·추정 코드
├─ data/
│  ├─ raw/                    한국은행 원자료 (커밋 제외, MANIFEST만)
│  └─ processed/              통합 패널
└─ output/                    표·그림 산출물
```

---

## Những gì đã làm và chưa làm

| Giai đoạn | Trạng thái |
|---|---|
| Thiết kế nghiên cứu (mục tiêu, giả thuyết, mô hình) | Hoàn thành |
| Suy ra hàm cầu lao động | Hoàn thành — đã sửa 1 lỗi công thức (2026-12) |
| Chốt danh mục dữ liệu | Hoàn thành (11 loại của Ngân hàng Trung ương Hàn Quốc + 4 loại bên ngoài) |
| Thu thập dữ liệu | **Đang tiến hành** |
| Tiền xử lý và ước lượng | Chưa bắt đầu |
| Giải thích Phần 1–4 (Chương 0–20) | Hoàn thành |
| Sân tập thực hành | Hoàn thành |
| Giải thích Phần 5 (kết quả) | Sau khi có dữ liệu |

> **Lưu ý** Không có tài liệu nào trong kho lưu trữ này chứa số liệu kết quả ước lượng. Các con số xuất hiện trong ghi chú công việc trước đây (độ co giãn thay thế 1.034, v.v.) là giá trị chạy bằng số ngẫu nhiên để kiểm tra xem cấu trúc mô hình có hoạt động hay không, và sẽ bị loại bỏ. Danh sách chi tiết nằm ở chú thích [N1] trong `docs/research_protocol.md`.

---

## Cách tái lập

```bash
python src/01_parse_ecos.py      # 원자료 → 변수별 시리즈
python src/02_build_panel.py     # 시리즈 → data/processed/panel_monthly.csv
python src/03_diagnostics.py     # 기술통계·결측·단위근
python src/04_estimate_ces.py    # 대체탄력성 추정
python src/05_robustness.py      # 강건성 검증
```

Môi trường và hạt giống số ngẫu nhiên được ghi trong `docs/research_protocol.md` §2.7.

---

Viết bởi Ahn Sangsun ([giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html)) · Giám đốc điều hành M-Robo
Hình nhân vật: [Fruit Fly Lab · Expression Library](https://adminmrobo.github.io/fruitfly-lab-expressions/)
