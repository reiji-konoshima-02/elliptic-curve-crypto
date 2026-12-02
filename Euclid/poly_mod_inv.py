"""
Algorithm 35 Fp[X]/(f) における逆元(多項式の拡張ユークリッドの互除法を利用) poly_mod_inv(a, f, p)
"""

import ast
import poly_ex_euclid as ee
import poly_mult as pm
import poly_div as pd


def poly_mod_inv(a, f, p):
    [d, x, y] = ee.poly_ex_euclid(a, f, p)
    if len(d) != 1:
        return None
    c = pow(d[0], -1, p)
    inv = pm.poly_mult([c], x, p)
    return pd.poly_div(inv, f, p)[1]


if __name__ == "__main__":
    a = ast.literal_eval(input())
    f = ast.literal_eval(input())
    p = int(input())
    g = poly_mod_inv(a, f, p)
    print(f"{g}")