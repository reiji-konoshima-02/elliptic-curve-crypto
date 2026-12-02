"""
Algorithm 29 多項式の係数を mod p poly_coef_mod(a, p)
"""

import ast
import numpy as np


def poly_coef_mod(a, p):
    b = np.mod(np.array(a), p)
    nz = np.nonzero(b)[0]
    if len(nz) == 0:
        return []
    return b[nz[0]:].tolist()


if __name__ == "__main__":
    a = ast.literal_eval(input())
    p = int(input())
    g = poly_coef_mod(a, p)
    print(f"{g}")