import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.asarray(A)
    rows, cols = np.shape(A)
    r_idx = np.arange(rows)[None, :]  # Shape: (1, rows)
    c_idx = np.arange(cols)[:, None]  # Shape: (cols, 1)
    
    A_T = A[r_idx, c_idx]
    return A_T
