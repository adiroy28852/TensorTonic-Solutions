import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here

    mean_ = np.mean(x)
    sum = 0
    for ind, val in enumerate(x):
        sum = sum + (val - mean_)**2

    sum = sum*(1/(len(x)-1))
    
    return {"variance" : float(sum), "standard_deviation" : float(np.sqrt(sum))}
