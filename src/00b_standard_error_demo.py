"""
해설 19장 — 연간 자료를 월로 늘리면 표준오차가 어떻게 되는지 보인다.

관계가 전혀 없는 두 변수(참값 0)를 만들어 놓고,
(1) 연간 17개 그대로 회귀한 경우
(2) 같은 값을 12번 복제해 월 204개로 만든 뒤 회귀한 경우
를 비교한다. 행은 12배로 늘지만 정보는 그대로이므로,
(2)에서는 표준오차가 거짓으로 작아지고 없는 관계가 '유의하게' 나온다.

    python src/00b_standard_error_demo.py
"""

import numpy as np

SEED = 20261220
YEARS = 17        # 2010~2026 연간 관측치 수
MONTHS_PER_YEAR = 12
REPEATS = 4000    # 모의실험 횟수


def ols_slope_and_se(x, y):
    """기울기와 그 표준오차를 구한다."""
    design = np.column_stack([np.ones(len(x)), x])
    coef = np.linalg.lstsq(design, y, rcond=None)[0]
    resid = y - design @ coef
    sigma2 = resid @ resid / (len(x) - 2)
    se = np.sqrt(sigma2 * np.linalg.inv(design.T @ design)[1, 1])
    return coef[1], se


def main():
    rng = np.random.default_rng(SEED)
    se_year, se_month = [], []
    wrong_year, wrong_month = 0, 0

    for _ in range(REPEATS):
        x = rng.normal(0, 1, YEARS)
        y = rng.normal(0, 1, YEARS)          # x 와 아무 관계가 없다. 참값은 0

        slope_y, se_y = ols_slope_and_se(x, y)
        se_year.append(se_y)
        if abs(slope_y / se_y) > 1.96:
            wrong_year += 1

        # 같은 값을 12번 복제해 월별로 늘린다 (해설 18장의 방식)
        xm = np.repeat(x, MONTHS_PER_YEAR)
        ym = np.repeat(y, MONTHS_PER_YEAR)
        slope_m, se_m = ols_slope_and_se(xm, ym)
        se_month.append(se_m)
        if abs(slope_m / se_m) > 1.96:
            wrong_month += 1

    mean_year, mean_month = np.mean(se_year), np.mean(se_month)

    print(f"모의실험 {REPEATS}회, 난수 시드 {SEED}\n")
    print("[표준오차]")
    print(f"  연간 {YEARS}개      : {mean_year:.4f}")
    print(f"  월간 {YEARS * MONTHS_PER_YEAR}개     : {mean_month:.4f}"
          f"   ({mean_year / mean_month:.2f}배 작아짐)")
    print(f"  참고: sqrt({MONTHS_PER_YEAR}) = {np.sqrt(MONTHS_PER_YEAR):.2f}\n")

    print("[관계가 없는데 '유의하다'고 잘못 판정한 비율]")
    print(f"  연간 {YEARS}개      : {wrong_year / REPEATS:.1%}   (5% 근처여야 정상)")
    print(f"  월간 {YEARS * MONTHS_PER_YEAR}개     : {wrong_month / REPEATS:.1%}   <- 거짓 양성")
    print("\n행을 늘려도 정보는 늘지 않는다. 표준오차 보정이 필요한 이유다.")
    print("(연구 절차서 주석 N3)")


if __name__ == "__main__":
    main()
