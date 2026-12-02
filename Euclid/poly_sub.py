"""
Algorithm 32 Fp 上の多項式の減算 poly_sub(a, b, p)
"""

import ast
import poly_coef_mod as pcm


def poly_sub(a, b, p):
    a = pcm.poly_coef_mod(a, p)
    b = pcm.poly_coef_mod(b, p)
    n = max(len(a), len(b))
    result = [0] * n
    for i in range(len(a)):
        result[i + n - len(a)] = (result[i + n - len(a)] + a[i]) % p
    for i in range(len(b)):
        result[i + n - len(b)] = (result[i + n - len(b)] - b[i]) % p
    return pcm.poly_coef_mod(result, p)


if __name__ == "__main__":
    a = ast.literal_eval(input())
    b = ast.literal_eval(input())
    p = int(input())
    g = poly_sub(a, b, p)
    print(f"{g}")