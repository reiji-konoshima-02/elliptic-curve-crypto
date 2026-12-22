"""
Algorithm 57 有限体上のJacobian 座標系の楕円曲線2 倍算mod jac ec dbl(x1,y1,z1,a,p)
"""
def mod_jac_ec_dbl(x1, y1, z1, a, p):
    t1 = y1 * y1
    t1 = t1 % p
    t2 = z1 * z1
    t2 = t2 % p
    t3 = (y1 + z1) * (y1 + z1) - t1 - t2
    t3 = t3 % p
    t4 = t1 * t1
    t4 = t4 % p
    t1 = (x1 + t1) * (x1 + t1)
    t1 = t1 % p
    t5 = x1 * x1
    t5 = t5 % p
    t1 = 2 * (t1 - t5 - t4)
    t2 = t2 * t2
    t2 = t2 % p
    t2 = 3 * t5 + a * t2
    t2 = t2 % p
    t5 = t2 * t2 - 2 * t1
    t5 = t5 % p
    t1 = t1 - t5
    t1 = t2 * t1
    t4 = t1 - 8 * t4
    t4 = t4 % p
    return [t5, t4, t3]

if __name__ == "__main__":
    x1 = int(input())
    y1 = int(input())
    z1 = int(input())
    a = int(input())
    p = int(input())
    result = mod_jac_ec_dbl(x1, y1, z1, a, p)
    print(f"[{result[0]}, {result[1]}, {result[2]}]")