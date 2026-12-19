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

    print("[10장 · 임금이 1% 오를 때 노동수요 변화]")
    wage, rental = 2.0, 1.0
    before = labour_demand_textbook(100, wage, rental, SIGMA)
    after = labour_demand_textbook(100, wage * 1.01, rental, SIGMA)
    print(f"  수치로: {(after / before - 1) * 100:.3f}%")
    ratio = capital_labour_ratio(wage / rental, SIGMA)
    capital_share = ratio * rental / (wage + ratio * rental)
    print(f"  식으로: -sigma x 자본몫 = -{SIGMA:.3f} x {capital_share:.3f} = {-SIGMA * capital_share:.3f}%")
    print("  (수치는 1% 구간 평균이라 소수 셋째 자리에서 조금 다르다)")


if __name__ == "__main__":
    main()
