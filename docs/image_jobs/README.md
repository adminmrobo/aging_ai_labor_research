# 그림 작업 꾸러미

GPT 이미지 API로 그림을 만들기 위한 요청 파일입니다.

| 파일 | 하는 일 |
|---|---|
| `build_jobs.py` | 인물 고정값과 공통 수위 기준을 조합해 `jobs.jsonl`을 만든다 |
| `jobs.jsonl` | 한 줄에 그림 하나. 직접 고치지 말고 `build_jobs.py`를 고쳐 다시 만든다 |
| `refs/` | 참고 그림 6종 (fruitfly-lab-expressions 에서 가져옴) |

## 다시 만들기

```bash
python docs/image_jobs/build_jobs.py
```

## 꾸러미로 묶기

```bash
python <스킬폴더>/scripts/pack_jobs.py \
    docs/image_jobs/jobs.jsonl \
    docs/image_jobs/refs \
    일할사람이줄어든다_GPT작업_5장.zip \
    --title "일할 사람이 줄어든다 — 표지와 부 머리그림"
```

자세한 내용은 `../image_spec.md`를 보십시오.
