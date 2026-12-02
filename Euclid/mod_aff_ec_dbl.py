"""
Algorithm 51 有限体上アファイン座標系の楕円曲線2 倍算mod aﬀ ec dbl(x1,y1,a,p)
"""

from fractions import Fraction
from inv import inv


def mod_aff_ec_dbl(x1, y1, a, p):
    t1 = 2 * y1
    t1 = t1 % p
    t1 = inv(t1, p)
    t2 = 3 * x1 * x1 + a
    t2 = t2 % p
    t1 = t1 * t2
    t1 = t1 % p
    t2 = t1 * t1 - 2 * x1
    t2 = t2 % p
    t1 = t1 * (x1 - t2) - y1
    t1 = t1 % p
    return [t2, t1]


if __name__ == "__main__":
    x1 = int(input())
    y1 = int(input())
    a = int(input())
    p = int(input())
    result = mod_aff_ec_dbl(x1, y1, a, p)
    print(f"[{result[0]}, {result[1]}]")