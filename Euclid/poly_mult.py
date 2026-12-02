"""
Algorithm 33 Fp 上の多項式の乗算poly mult(a,b,p)
"""

import ast
import poly_coef_mod as pcm


def poly_mult(a, b, p):
    a = pcm.poly_coef_mod(a, p)
    b = pcm.poly_coef_mod(b, p)
    if not a or not b:
        return []
    result = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            result[i + j] = (result[i + j] + a[i] * b[j]) % p
    return pcm.poly_coef_mod(result, p)


if __name__ == "__main__":
    a = ast.literal_eval(input())
    b = ast.literal_eval(input())
    p = int(input())
    g = poly_mult(a, b, p)
    print(f"{g}")