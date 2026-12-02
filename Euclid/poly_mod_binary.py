"""
Algorithm 36 多項式の法f 上のバイナリ法poly mod binary(g,k,f,n)
"""

import ast
import poly_mult as pm


def poly_mod_binary(g, k, f, n):
    if k.bit_length() > n:
        raise ValueError("k のビット長が n を超えています")
    y = 1
    for i in range(n - 1, -1, -1):
        y = pm.poly_mult(y, y, f)
        if (k >> i) & 1:
            y = pm.poly_mult(y, g, f)
    return y

if __name__ == "__main__":
    g = ast.literal_eval(input())
    f = ast.literal_eval(input())
    k = int(input())
    n = int(input())
    g = poly_mod_binary(g, k, f, n)
    print(f"{g}")