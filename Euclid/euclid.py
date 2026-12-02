"""
Algorithm 24 ユークリッドの互除法 euclid(a, b)
"""


def euclid(a, b):
    while b != 0:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    a = int(input())
    b = int(input())
    g = euclid(a, b)
    print(f"{g}")