"""
Algorithm 50 有限体上アファイン座標系の楕円曲線加算mod aﬀ ec add(x1,y1,x2,y2,p)
"""

from fractions import Fraction
from inv import inv


def mod_aff_ec_add(x1, y1, x2, y2, p):
    t1 = x2 - x1
    t1 = inv(t1, p)
    t1 = t1 * (y2 - y1)
    t1 = t1 % p
    t2 = t1 * t1 - x1 - x2
    t2 = t2 % p
    t1 = t1 * (x1 - t2) - y1
    t1 = t1 % p
    return [t2, t1]


if __name__ == "__main__":
    x1 = int(input())
    y1 = int(input())
    x2 = int(input())
    y2 = int(input())
    p = int(input())
    result = mod_aff_ec_add(x1, y1, x2, y2, p)
    print(f"[{result[0]}, {result[1]}]")