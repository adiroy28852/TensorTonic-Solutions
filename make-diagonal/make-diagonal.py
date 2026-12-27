import numpy as np

def make_diagonal(v):
    size = len(v)
    res = []
    for i in range (size):
        temp = []
        for j in range (size):
            if i==j:
                temp.append(v[i])
            else:
                temp.append(0)
        res.append(temp)
    return np.array(res)
