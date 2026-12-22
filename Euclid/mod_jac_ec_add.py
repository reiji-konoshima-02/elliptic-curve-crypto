"""
Algorithm 56 有限体上のJacobian 座標系の楕円曲線加算mod jac ec add(x1,y1,z1,x2,y2,z2,p)
"""
def mod_jac_ec_add(x1, y1, z1, x2, y2, z2, p):
    t1 = z2 * z2
    t1 = t1 % p
    t2 = (z1 + z2)*(z1 + z2) - t1
    t2 = t2 % p
    t3 = x1 * t1
    t3 = t3 % p
    t1 = t1 * z2
    t1 = t1 % p
    t1 = y1 * t1
    t1 = t1 % p
    t4 = z1 * z1
    t4 = t4 % p
    t2 = t2 - t4
    t5 = x2 * t4
    t5 = t5 % p
    t4 = t4 * z1
    t4 = t4 % p
    t4 = t4 * y2
    t4 = t4 % p
    t5 = t5 - t3
    t2 = t2 * t5
    t2 = t2 % p
    t4 = 2 * (t4 -t1)
    t6 = (2 * t5) * (2 * t5)
    t6 = t6 % p
    t5 = t5 * t6
    t5 = t5 % p
    t3 = t3 * t6
    t3 = t3 % p
    t6 = t4 * t4 - t5 -2 * t3
    t6 = t6 % p
    t3 = t3 - t6
    t3 = t4 * t3
    t3 = t3 % p
    t1 = t1 * t5
    t1 = t1 % p
    t1 = t3 - 2 * t1
    t1 = t1 % p
    return [t6, t1, t2]

if __name__ == "__main__":
    x1 = int(input())
    y1 = int(input())
    z1 = int(input())
    x2 = int(input())
    y2 = int(input())
    z2 = int(input())
    p = int(input())
    result = mod_jac_ec_add(x1, y1, z1, x2, y2, z2, p)
    print(f"[{result[0]}, {result[1]}, {result[2]}]")