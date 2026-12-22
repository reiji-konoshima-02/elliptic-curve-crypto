from mod_aff_ec_exp import mod_aff_ec_exp

if __name__ == "__main__":
    x0 = int(input(), 16)
    y0 = int(input(), 16)
    a = int(input())
    k = int(input())
    p = pow(2, 256) - pow(2, 224) + pow(2, 192) + pow(2, 96) - 1
    n = int(input())
    result = mod_aff_ec_exp(a, x0, y0, k, p, n)
    print(f"[{result[0]}, {result[1]}]")