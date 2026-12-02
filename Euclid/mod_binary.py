"""
Algorithm 40 法 p 上のバイナリ法 mod_binary(g, k, p, n)
"""


def mod_binary(g, k, p, n):
    if k.bit_length() > n:
        raise ValueError("k のビット長が n を超えています")
    y = 1
    for i in range(n - 1, -1, -1):
        y = y * y % p
        if (k >> i) & 1:
            y = y * g % p
    return y

if __name__ == "__main__":
    g = int(input())
    k = int(input())
    p = int(input())
    n = int(input())
    y = mod_binary(g, k, p, n)
    print(f"{y}")