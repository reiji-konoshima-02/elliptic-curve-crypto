"""
Algorithm 31 Fp 上の多項式のユークリッドの互除法poly euclid(a,b,p)
"""

import ast
import poly_coef_mod as pcm
import poly_div as pd

def poly_euclid(a, b, p):
    a = pcm.poly_coef_mod(a, p)
    b = pcm.poly_coef_mod(b, p)
    while b :
        q, r = pd.poly_div(a, b, p)
        a = b
        b = r
    return a


if __name__ == "__main__":
    a = ast.literal_eval(input())
    b = ast.literal_eval(input())
    p = int(input())
    g = poly_euclid(a, b, p)
    print(f"{g}")