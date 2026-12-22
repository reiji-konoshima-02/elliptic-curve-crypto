from mod_aff_ec_exp import mod_aff_ec_exp
from mod_jac_ec_exp import mod_jac_ec_exp
import time
import mst as mst
from time_check import time_check

if __name__ == "__main__":
    x0 = int(input(), 16)
    y0 = int(input(), 16)
    z0 = int(input(), 16)
    a = int(input())
    k = int(input())
    p = pow(2, 256) - pow(2, 224) + pow(2, 192) + pow(2, 96) - 1
    n = int(input())
    times = []
    for _ in range(10**4):
        ts = time.perf_counter()
        mod_aff_ec_exp(a, x0, y0, k, p, n)
        te = time.perf_counter()
        times.append(time_check(ts, te))
    for _ in range(10**4):
        ts = time.perf_counter()
        mod_jac_ec_exp(a, x0, y0, z0, k, p, n)
        te = time.perf_counter()
        times.append(time_check(ts, te))
    print(f"[{mst.mst(times)[0]}, {mst.mst(times)[1]}]")