"""
Algorithm 25 拡張ユークリッドの互除法 exEuclidExp(a, b)
"""


def exEuclidExp(a, b):
    counter = 0
    if b == 0:
        return [a, 1, 0, counter]
    [d, x, y, counter] = exEuclidExp(b, a % b)
    counter += 1
    return [d, y, x - (a // b) * y, counter]


if __name__ == "__main__":
    a = int(input())
    b = int(input())
    g = exEuclidExp(a, b)
    print(f"{g}")