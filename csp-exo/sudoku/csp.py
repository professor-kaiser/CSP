import numpy as np

def sudoku(shape, frame_stride):
    # Domain
    D = np.arange(shape)

    # Constraint
    C = lambda i, j: (i*frame_stride + i//frame_stride + j) % shape + 1

    # Variables (statisfy constraint)
    X = np.fromfunction(C, (shape, shape), dtype=int)

    for block in np.arange(0, shape, frame_stride):
        np.random.shuffle(X[block:block+frame_stride, :])
        np.random.shuffle(X[:, block:block+frame_stride].T)

    return X

# Solution
S = sudoku(9, 3)

print(S)
