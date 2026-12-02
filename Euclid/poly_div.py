"""
Algorithm 30 Fp 上の多項式の除算poly div(a,b,p)
"""

import ast
import poly_coef_mod as pcm

def poly_div(a, b, p):
    a = pcm.poly_coef_mod(a, p)
    b = pcm.poly_coef_mod(b, p)
    q = [0] * max(len(a) - len(b) + 1, 0)
    while len(a) >= len(b):
        k = len(a) - len(b)          # 次数の差
        idx = len(q) - k - 1         # 商のどの係数か
        while a[0] != 0:             # 主係数が 0 になるまで b を引く
            for i in range(len(b)):
                a[i] = (a[i] - b[i]) % p
            q[idx] = (q[idx] + 1) % p
        a = pcm.poly_coef_mod(a, p)      # 先頭の 0 を消す
    return [q, a]


if __name__ == "__main__":
    a = ast.literal_eval(input())
    b = ast.literal_eval(input())
    p = int(input())
    g = poly_div(a, b, p)
    print(f"{g}")