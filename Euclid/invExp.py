"""
Algorithm 28 逆元計算のループ回数計測(拡張ユークリッドを利用) invExp(a,n)
"""


def ex_euclid(a, n):
    counter = 0
    if n == 0:
        return [a, 1, 0, counter]
    [d, x, y, counter] = ex_euclid(n, a % n)
    counter += 1
    return [d, y, x - (a // n) * y, counter]


def invExp(a, n):
    [d, x, y, counter] = ex_euclid(a, n)
    if d == 1:
        return x % n ,counter
    else:
        return None


if __name__ == "__main__":
    a = int(input())
    n = int(input())
    g ,counter= invExp(a, n)
    print(f"{g},{counter}")