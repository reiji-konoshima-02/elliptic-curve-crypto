"""
Algorithm 58 (参考) 有限体上のJacobian 座標系の楕円曲線バイナリ法mod jac ec exp(a,x0,y0,z0,k,p,n)
"""

from mod_jac_ec_dbl import mod_jac_ec_dbl
from mod_jac_ec_add import mod_jac_ec_add


def mod_jac_ec_exp(a, x0, y0, z0, k, p, n):
    x1 = x0
    y1 = y0
    z1 = z0
    k = bin(k)[2:].zfill(n)  # k を 2 進数に変換
    flag = 0
    for i in range(len(k)):
        if flag == 0:
            if k[i] == '1':
                flag = 1
        else:
            x1, y1, z1 = mod_jac_ec_dbl(x1, y1, z1, a, p)
            if k[i] == '1':
                x1, y1, z1 = mod_jac_ec_add(x1, y1, z1, x0, y0, z0, p)
    return [x1, y1, z1]

if __name__ == "__main__":
    x0 = int(input())
    y0 = int(input())
    z0 = int(input())
    a = int(input())
    k = int(input())
    p = int(input())
    n = int(input())
    result = mod_jac_ec_exp(a, x0, y0, z0, k, p, n)
    print(f"[{result[0]}, {result[1]}, {result[2]}]")