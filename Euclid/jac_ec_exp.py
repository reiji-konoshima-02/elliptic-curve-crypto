"""
Algorithm 52 有限体上アファイン座標系の楕円曲線バイナリ法mod aﬀ ec exp(a,x0,y0,k,p,n)
"""

from jac_ec_dbl import jac_ec_dbl
from jac_ec_add import jac_ec_add


def jac_ec_exp(a, x0, y0, z0, k):
    x1 = x0
    y1 = y0
    z1 = z0
    k = bin(k)[2:]  # k を 2 進数に変換
    for i in range(1, len(k)):
        x1, y1, z1 = jac_ec_dbl(x1, y1, z1, a)
        if k[i] == '1':
            x1, y1, z1 = jac_ec_add(x1, y1, z1, x0, y0, z0)
    return [x1, y1, z1]


if __name__ == "__main__":
    x0 = int(input())
    y0 = int(input())
    z0 = int(input())
    a = int(input())
    k = int(input())
    result = jac_ec_exp(a, x0, y0, z0, k)
    print(f"[{result[0]}, {result[1]}, {result[2]}]")