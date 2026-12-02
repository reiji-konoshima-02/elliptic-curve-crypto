"""
Algorithm 26 逆元(拡張ユークリッドの互除法を利用) inv(a,n)
"""
import ex_euclid as ee

def inv(a, n):
    [d, x, y] = ee.ex_euclid(a, n)
    if d == 1:
        return x % n
    else:
        return None


if __name__ == "__main__":
    a = int(input())
    n = int(input())
    g = inv(a, n)
    print(f"{g}")