"""
해설 1부에 쓰는 예시 숫자를 검산한다.

해설 본문에 나오는 모든 수치는 이 스크립트가 찍어 주는 값과 같아야 한다.
값을 고칠 일이 생기면 본문과 docs/content_plan.md §6을 함께 고친다.

    python src/00_verify_examples.py
"""

ALPHA = 0.6      # 노동 분배모수
RHO = 0.5        # 대체모수
A = 13.588       # 기술 수준 (사람 10명·기계 5대에서 빵 100개가 되도록 맞춘 값)
SIGMA = 1 / (1 + RHO)


def ces(labour, capital, alpha=ALPHA, rho=RHO, a=A):
    """CES 생산함수. 사람과 기계를 넣으면 빵 개수가 나온다."""
    inner = alpha * labour ** -rho + (1 - alpha) * capital ** -rho
    return a * inner ** (-1 / rho)


def capital_needed(labour, target, lo=1.0, hi=100.0):
    """사람이 줄었을 때 같은 빵 개수를 내려면 기계가 몇 대 필요한지 이분법으로 찾는다."""
    for _ in range(200):
        mid = (lo + hi) / 2
        if ces(labour, mid) < target:
            lo = mid
        else:
            hi = mid
    return lo


def capital_labour_ratio(price_ratio, sigma, alpha=ALPHA):
    """최적 자본/노동 비율.  K/L = [((1-alpha)/alpha) * (w/r)] ** sigma"""
    return ((1 - alpha) / alpha * price_ratio) ** sigma


def labour_demand_bracket(output, wage, rental, sigma, alpha=ALPHA, a=A):
    """노동수요함수 — 절차서 식 (6), 대괄호 형태."""
    bracket = alpha + (1 - alpha) ** sigma * alpha ** (1 - sigma) * (wage / rental) ** (sigma - 1)
    return (output / a) * bracket ** (sigma / (1 - sigma))


def labour_demand_textbook(output, wage, rental, sigma, alpha=ALPHA, a=A):
    """노동수요함수 — 절차서 식 (6'), 교과서 형태. (6)과 같은 값이 나와야 한다."""
    bracket = alpha ** sigma * wage ** (1 - sigma) + (1 - alpha) ** sigma * rental ** (1 - sigma)
    return (output / a) * alpha ** sigma * wage ** -sigma * bracket ** (sigma / (1 - sigma))


WAGE = 20.0      # 사람 한 명을 쓰는 값 (만원)
RENTAL = 10.0    # 기계 한 대를 쓰는 값 (만원)


def labour_needed(capital, target=100.0, lo=0.5, hi=200.0):
    """기계 대수를 정해 놓고, 목표 생산량을 내려면 사람이 몇 명 필요한지 찾는다."""
    for _ in range(300):
        mid = (lo + hi) / 2
        if ces(mid, capital) < target:
            lo = mid
        else:
            hi = mid
    return lo


def main():
    print(f"대체탄력성 sigma = {SIGMA:.4f}\n")

    print("[1부 · 빵 공장 예시]")
    base = ces(10, 5)
    print(f"  사람 10명, 기계 5대   -> 빵 {base:.1f}개")
    print(f"  사람  9명, 기계 5대   -> 빵 {ces(9, 5):.1f}개")
    need = capital_needed(9, base)
    print(f"  사람  9명, 기계 {need:.2f}대 -> 빵 {ces(9, need):.1f}개  (같은 양 회복)")
    print(f"  사람  8명, 기계 5대   -> 빵 {ces(8, 5):.1f}개\n")

    print("[5장 · 요소가격비가 10% 오를 때 자본/노동 비율]")
    for sigma in (SIGMA, 1.0, 1.5):
        before = capital_labour_ratio(3.0, sigma)
        after = capital_labour_ratio(3.3, sigma)
        print(f"  sigma={sigma:.3f}: {before:.3f} -> {after:.3f}  ({(after / before - 1) * 100:+.1f}%)")
    print()

    print("[9장 · 노동수요함수 두 형태가 같은 값인지 확인]")
    for sigma in (SIGMA, 1.4):
        one = labour_demand_bracket(100, 2.0, 1.0, sigma)
        two = labour_demand_textbook(100, 2.0, 1.0, sigma)
        mark = "일치" if abs(one - two) < 1e-9 else "불일치"
        print(f"  sigma={sigma:.3f}: 식(6)={one:.6f}  식(6')={two:.6f}  -> {mark}")
    print()

    print("[6장 · 빵 100개를 만드는 조합과 비용]")
    print(f"  사람 한 명 {WAGE:.0f}만원, 기계 한 대 {RENTAL:.0f}만원")
    for capital in (3, 4, 5, 6, 7, 8, 9, 10):
        labour = labour_needed(capital)
        cost = WAGE * labour + RENTAL * capital
        print(f"  사람 {labour:5.2f}명  기계 {capital:4.1f}대  비용 {cost:7.1f}만원")

    # 비용이 가장 적은 조합을 삼분 탐색으로 찾는다
    lo, hi = 2.0, 20.0
    cost_of = lambda k: WAGE * labour_needed(k) + RENTAL * k
    for _ in range(200):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if cost_of(m1) < cost_of(m2):
            hi = m2
        else:
            lo = m1
    k_opt = (lo + hi) / 2
    l_opt = labour_needed(k_opt)
    print(f"  -> 가장 싼 조합: 사람 {l_opt:.2f}명, 기계 {k_opt:.2f}대, 비용 {WAGE * l_opt + RENTAL * k_opt:.1f}만원\n")

    print("[8장 · 최적 투입비율]")
    ratio = capital_labour_ratio(WAGE / RENTAL, SIGMA)
    print(f"  식으로 구한 K/L = {ratio:.4f}")
    print(f"  위에서 찾은 K/L = {k_opt / l_opt:.4f}  -> 두 값이 같아야 한다\n")

    print("[9장 · 노동수요식이 같은 사람 수를 내놓는지]")
    print(f"  노동수요식: {labour_demand_textbook(100, WAGE, RENTAL, SIGMA):.2f}명")
    print(f"  비용 비교로 찾은 값: {l_opt:.2f}명\n")

    print("[10장 · 임금이 1% 오를 때 노동수요 변화]")
    before = labour_demand_textbook(100, WAGE, RENTAL, SIGMA)
    after = labour_demand_textbook(100, WAGE * 1.01, RENTAL, SIGMA)
    print(f"  사람 {before:.3f} -> {after:.3f}명  ({(after / before - 1) * 100:+.3f}%)")
    capital_share = ratio * RENTAL / (WAGE + ratio * RENTAL)
    print(f"  식으로: -sigma x 자본몫 = -{SIGMA:.3f} x {capital_share:.3f} = {-SIGMA * capital_share:.3f}%")
    print("  (수치는 1% 구간 평균이라 소수 셋째 자리에서 조금 다르다)")
    ratio_after = capital_labour_ratio(WAGE * 1.01 / RENTAL, SIGMA)
    print(f"  기계는 {ratio * before:.2f} -> {ratio_after * after:.2f}대\n")

    print("[11장 · 나이를 반영한 유효 노동]")
    print("  젊은 사람 1.0, 고령 사람 0.85로 세고, 머릿수는 10명·기계는 5대로 고정")
    for share in (0.0, 0.2, 0.4, 0.6):
        old = 10 * share
        effective = (10 - old) * 1.0 + old * 0.85
        print(f"  고령 비중 {share:.0%}: 유효 노동 {effective:5.2f}명분 -> 빵 {ces(effective, 5):.1f}개")
    print()

    print("[13장 · 사람이 귀해져 임금이 오르면 기계 쪽으로 간다]")
    base_ratio = capital_labour_ratio(WAGE / RENTAL, SIGMA)
    for rise in (1.0, 1.1, 1.2, 1.3):
        wage = WAGE * rise
        now = capital_labour_ratio(wage / RENTAL, SIGMA)
        print(f"  임금 {wage:.0f}만원: K/L = {now:.4f}  ({(now / base_ratio - 1) * 100:+.1f}%)")
    print()

    print("[14장 · 이민 노동을 같은 요소로 묶으면]")
    labour, capital = 6.831, 8.28
    print(f"  묶기 전: 사람 {labour:.2f}명, 기계 {capital:.2f}대 -> 빵 {ces(labour, capital):.1f}개")
    joined = labour + 2
    print(f"  이민 2명을 같은 요소로 더하면: 사람 {joined:.2f}명 -> 빵 {ces(joined, capital):.1f}개")
    step = 1e-5
    mp_before = (ces(labour + step, capital) - ces(labour - step, capital)) / (2 * step)
    mp_after = (ces(joined + step, capital) - ces(joined - step, capital)) / (2 * step)
    print(f"  사람 한 명이 더 늘리는 빵: {mp_before:.3f}개 -> {mp_after:.3f}개"
          f"  ({(mp_after / mp_before - 1) * 100:+.1f}%)")
    print("  -> 한 명이 더 늘리는 빵이 줄면 임금도 내려간다. 이것이 Borjas 가 말한 경로다.")


if __name__ == "__main__":
    main()
