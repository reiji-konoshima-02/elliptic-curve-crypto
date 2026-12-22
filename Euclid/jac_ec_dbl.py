"""
Algorithm 54 Q 上のJacobian 座標系の楕円曲線2 倍算jac ec dbl(x1,y1,z1,a)
"""
def jac_ec_dbl(x1, y1, z1, a):
    t1 = y1 * y1
    t2 = z1 * z1
    t3 = (y1 + z1) * (y1 + z1) - t1 - t2
    t4 = t1 * t1
    t1 = (x1 + t1) * (x1 + t1)
    t5 = x1 * x1
    t1 = 2 * (t1 - t5 - t4)
    t2 = t2 * t2
    t2 = 3 * t5 + a * t2
    t5 = t2 * t2 - 2 * t1
    t1 = t1 - t5
    t1 = t2 * t1
    t4 = t1 - 8 * t4
    return [t5, t4, t3]

if __name__ == "__main__":
    x1 = int(input())
    y1 = int(input())
    z1 = int(input())
    a = int(input())
    result = jac_ec_dbl(x1, y1, z1, a)
    print(f"[{result[0]}, {result[1]}, {result[2]}]")