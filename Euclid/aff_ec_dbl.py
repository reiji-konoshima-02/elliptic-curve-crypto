"""
Algorithm 48 Q 上アファイン座標系の楕円曲線2倍算 aff_ec_dbl(x1, y1, a)
"""

from fractions import Fraction


def aff_ec_dbl(x1, y1, a):
    t1 = 2 * y1
    t1 = 1 / t1
    t2 = 3 * x1 * x1 + a
    t1 = t1 * t2
    t2 = t1 * t1 - 2 * x1
    t1 = t1 * (x1 - t2) - y1
    return [t2, t1]


if __name__ == "__main__":
    x1 = Fraction(input())
    y1 = Fraction(input())
    a = Fraction(input())
    result = aff_ec_dbl(x1, y1, a)
    print(f"[{result[0]}, {result[1]}]")