"""
Algorithm 49 Q 上アファイン座標系の楕円曲線バイナリ法aﬀ ec exp(a,x0,y0,k)
"""

from fractions import Fraction
from aff_ec_dbl import aff_ec_dbl
from aff_ec_add import aff_ec_add


def aff_ec_exp(a, x0, y0, k):
    x1 = x0
    y1 = y0
    k = bin(k)[2:]  # k を 2 進数に変換
    for i in range(1, len(k)):
        x1, y1 = aff_ec_dbl(x1, y1, a)
        if k[i] == '1':
            x1, y1 = aff_ec_add(x1, y1, x0, y0)
    return [x1, y1]


if __name__ == "__main__":
    x1 = Fraction(input())
    y1 = Fraction(input())
    a = Fraction(input())
    k = int(input())
    result = aff_ec_exp(a, x1, y1, k)
    print(f"[{result[0]}, {result[1]}]")