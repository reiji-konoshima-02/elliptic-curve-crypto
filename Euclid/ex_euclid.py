"""
Algorithm 25 拡張ユークリッドの互除法 ex_euclid(a, b)
"""


def ex_euclid(a, b):
    if b == 0:
        return [a, 1, 0]
    [d, x, y] = ex_euclid(b, a % b)
    return [d, y, x - (a // b) * y]


if __name__ == "__main__":
    a = int(input())
    b = int(input())
    g = ex_euclid(a, b)
    print(f"{g}")