from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    freq = Counter(x)
    max_freq = max(freq.values())

    most_freq = [k for k, v in freq.items() if v == max_freq]

    return {"mean" : np.mean(x), "median" : np.median(x), "mode" : min(most_freq)}