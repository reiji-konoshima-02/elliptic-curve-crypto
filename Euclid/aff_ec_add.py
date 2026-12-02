"""
Algorithm 47 Q 上アファイン座標系の楕円曲線加算 aff_ec_add(x1, y1, x2, y2)
"""

from fractions import Fraction


def aff_ec_add(x1, y1, x2, y2):
    t1 = x2 - x1
    t1 = 1 / t1
    t1 = t1 * (y2 - y1)
    t2 = t1 * t1 - x1 - x2
    t1 = t1 * (x1 - t2) - y1
    return [t2, t1]


if __name__ == "__main__":
    x1 = Fraction(input())
    y1 = Fraction(input())
    x2 = Fraction(input())
    y2 = Fraction(input())
    result = aff_ec_add(x1, y1, x2, y2)
    print(f"[{result[0]}, {result[1]}]")