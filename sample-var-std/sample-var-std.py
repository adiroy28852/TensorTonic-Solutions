import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here

    arr = np.asarray(x, dtype = float)

    var = np.var(arr, ddof = 1)
    std = np.sqrt(var)
    
    return {"variance" : var, "standard_deviation" : std}
