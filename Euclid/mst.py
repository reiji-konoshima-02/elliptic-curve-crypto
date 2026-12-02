"""
Algorithm 39 平均と標準偏差mst(T)
"""
import numpy as np

def mst(T):
    n = len(T)
    if n == 0:
        return 0, 0
    mean = np.mean(T)
    variance = np.var(T)
    stdev = np.sqrt(variance)
    return mean, stdev
