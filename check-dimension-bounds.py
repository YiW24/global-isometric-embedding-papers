"""Exact rational certificates for (13.1)–(13.11) of the embedding paper.

For n >= 2**256, h bounds 1/n and delta bounds ceil(sqrt(n))/n.
All tests use lower or upper bounds uniform on this entire interval.
Run with Python 3.8 or later. No third-party packages are required.
"""

from fractions import Fraction as F
from math import comb


def check(label, *conditions):
    if not all(conditions):
        raise ArithmeticError(f"{label}: failed uniform bound")
    print(f"{label}: verified")


def main():
    h = F(1, 2**256)
    delta = F(1, 2**127)
    d = 10
    m = d + 4
    groups = m + 12
    characters = 3 * groups
    positions = 4 * (5 * m * characters + 3 * comb(characters, 2))
    entries = 17 * positions + 8 * groups
    check("row templates", positions == 57876, entries == 984100)

    # p/n is between p_lo and p_hi. The projected dimension
    # a=p-2*floor(p/5)-3 satisfies a/n >= (3/5)*(p/n)-3/n.
    p_lo, p_hi = F(1, 20) - h, F(1, 20)
    a_lo = F(3, 5) * p_lo - 3 * h
    delta_row = 4 * delta + h                  # (Delta+1)/n
    check("13.1", 40 * delta < F(1, 10**31),
          10000 * delta_row < F(1, 100), F(1, 100) < F(3, 5) * p_lo)

    # r is an integer > 10000. In the second branch divide by n**2.
    check("13.2", 10001 * (a_lo / 5 - delta_row) > 3,
          a_lo**2 / 5 - 40 * delta > 3 * h)
    check("13.3", F(123, 40) - 3 - (m + 1) * h - 8 * delta > 0,
          F(31, 10) - F(123, 40) - h > 13 * delta)

    # J = 26*S + m + 7; S >= 2**128.  b**2 >= 4*n.
    j_hi = 27 * delta
    check("13.4", 4 - 2 > 1, m + 7 <= 2**128, j_hi < F(1, 1000))

    # u >= floor(n/4)-2*m-1. For every such u, c_I/n**2 >= 1/18.
    # s_t-s_u <= (2*m+1)*t with t <= n/4. Use q=N-2*n.
    check("13.5", F(1, 8) - (2 * m + 1) * h >= F(1, 9),
          1 - F(1, 4) - F(1, 8) >= F(1, 2),
          F(1, 18) - 40 * delta - (F(2 * m + 1, 4) + 3) * h - m * h**2 > 0)

    # For 4*n rows A decreases for prime pi >= 2 since
    # (4*n-L) > p*(1+1/pi). Raise the printed bound to power 20.
    # For 2*n rows replace pi+1 by pi and use pi >= 17.
    check("13.6", 4 - F(7, 5) > F(3, 2) * p_hi,
          16**20 * 2 < 3**52, 4**20 < 17**11)
    check("13.7", 2 - p_hi > F(7, 5), 4 - p_hi > F(31, 10) + h)

    r = 96
    k_lo, k_hi = F(1, 100) - h, F(1, 100)
    # (1+log2(n))/n decreases for n >= 2**256, hence is <= 257*h.
    check("13.8", k_lo > r * h + r**2 * 257 * h)
    exc_lo = 1 - k_hi
    check("13.9", 2 * j_hi + 128 * delta + 2 * h < exc_lo,
          1 - F(1, 8) + h + 128 * delta < exc_lo)
    target = 1 + h + p_hi
    check("13.10", 3 > target,
          64 * (p_lo - h - j_hi - 128 * delta - k_hi) > target,
          2 - 4 * p_hi - (2 * r**2 + 2 * r) * h - 2 * k_hi > target)

    cubic = min(comb(r - 7, 2), comb(r - 2, 2))
    groups_lo = F(1, 17 * r) - h
    groups_hi = F(1, 17 * r)
    check("13.11", cubic == 3916,
          k_lo - (1 + r**2) * h > 2 * j_hi + 2 * groups_hi + 2 * h,
          cubic * groups_lo > 2 + p_hi)


if __name__ == "__main__":
    main()
