import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.asarray(A)
    shape = np.shape(A)
    arr = np.zeros((shape[1], shape[0]))
    for i in range(shape[0]):
        for j in range(shape[1]):
            arr[j][i] = A[i][j]
    return arr
