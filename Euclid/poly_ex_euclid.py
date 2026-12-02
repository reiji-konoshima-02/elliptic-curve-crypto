"""
Algorithm 34 Fp 上の多項式の拡張ユークリッドの互除法 poly_ex_euclid(a, b, p)
"""

import ast
import poly_coef_mod as pcm
import poly_div as pd
import poly_sub as ps
import poly_mult as pm


def poly_ex_euclid(a, b, p):
    a = pcm.poly_coef_mod(a, p)
    b = pcm.poly_coef_mod(b, p)
    if not b:
        return [a, [1], []]
    [q, r] = pd.poly_div(a, b, p)
    [d, x, y] = poly_ex_euclid(b, r, p)
    return [d, y, ps.poly_sub(x, pm.poly_mult(q, y, p), p)]


if __name__ == "__main__":
    a = ast.literal_eval(input())
    b = ast.literal_eval(input())
    p = int(input())
    g = poly_ex_euclid(a, b, p)
    print(f"{g}")