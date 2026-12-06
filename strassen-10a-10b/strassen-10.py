import numpy as np
import re
import math

def next_power_of_two(n):
    return 1 << (n - 1).bit_length()

def load_matrix(filename):
    with open(filename, 'r') as f:
        content = f.read()
    nums = [int(x) for x in re.findall(r'-?\d+', content)]
    n = int(math.sqrt(len(nums)))
    return np.array(nums, dtype=np.int64).reshape(n, n)

def strassen(A, B, threshold=128):
    if len(A) <= threshold:
        return np.dot(A, B)
    n = len(A)
    m = n // 2
    A11, A12, A21, A22 = A[:m,:m], A[:m,m:], A[m:,:m], A[m:,m:]
    B11, B12, B21, B22 = B[:m,:m], B[:m,m:], B[m:,:m], B[m:,m:]
    P1 = strassen(A11 + A22, B11 + B22, threshold)
    P2 = strassen(A21 + A22, B11, threshold)
    P3 = strassen(A11, B12 - B22, threshold)
    P4 = strassen(A22, B21 - B11, threshold)
    P5 = strassen(A11 + A12, B22, threshold)
    P6 = strassen(A21 - A11, B11 + B12, threshold)
    P7 = strassen(A12 - A22, B21 + B22, threshold)
    C11 = P1 + P4 - P5 + P7
    C12 = P3 + P5
    C21 = P2 + P4
    C22 = P1 + P3 - P2 + P6
    return np.block([[C11, C12], [C21, C22]])

# Main program
n = 3000
A = load_matrix('10b.txt')  # Matrix A from 10b.txt
B = load_matrix('10a.txt')  # Matrix B from 10a.txt

# For Strassen: pad to next power of 2
pow2 = next_power_of_two(n)
pad = pow2 - n
A_pad = np.pad(A, ((0, pad), (0, pad)), mode='constant')
B_pad = np.pad(B, ((0, pad), (0, pad)), mode='constant')

# Multiply using hybrid Strassen
C_pad = strassen(A_pad, B_pad)

# Crop back to original size
C_strassen = C_pad[:n, :n]

# Sum of entries
sum_strassen = C_strassen.sum()
print("Sum using Strassen:", sum_strassen)

# Alternatively, using standard (NumPy optimized) multiplication
C_standard = np.dot(A, B)
sum_standard = C_standard.sum()
print("Sum using standard:", sum_standard)

# Efficient way to compute sum without full matrix
col_sums_A = A.sum(axis=0)
row_sums_B = B.sum(axis=1)
sum_efficient = np.dot(col_sums_A, row_sums_B)
print("Efficient sum:", sum_efficient)