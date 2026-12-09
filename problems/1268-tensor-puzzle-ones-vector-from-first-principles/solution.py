import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    # Your code here
    num = []
    for i in range(n):
        num.append(1.)
    return np.array(num)

    
    