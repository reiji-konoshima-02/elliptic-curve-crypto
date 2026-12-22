"""
Algorithm 59 (参考) Jacobian 座標からAﬃne 座標系への座標変換jac to aﬃn(X,Y,Z)
"""

from fractions import Fraction

def jac_to_affin(x0, y0, z0):
    x1 = x0
    y1 = y0
    z1 = Fraction(1, z0)   # 1/Z
    z2 = z1 * z1           # 1/Z^2
    x1 = x1 * z2           # X/Z^2
    z2 = z2 * z1           # 1/Z^3
    y1 = y1 * z2           # Y/Z^3
    return [x1, y1]


if __name__ == "__main__":
    x0 = int(input())
    y0 = int(input())
    z0 = int(input())
    result = jac_to_affin(x0, y0, z0)
    print(f"[{result[0]}, {result[1]}]")