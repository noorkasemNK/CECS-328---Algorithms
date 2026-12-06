import os
import re


def read_matrix_from_file(filepath):
    """
    Read a matrix from a file. Supports multiple formats:
    - Plain text with rows on separate lines
    - Comma-separated values
    - Format like {{row1}, {row2}, ...}
    """
    with open(filepath, 'r') as f:
        content = f.read().strip()

    # Try to parse different formats
    matrix = []

    # Check if it's in {{...}, {...}} format
    if '{{' in content and '}}' in content:
        # Extract the content between outer braces
        content = content.strip()
        if content.startswith('{{') and content.endswith('}}'):
            content = content[2:-2]  # Remove outer {{ and }}
        elif content.startswith('{') and content.endswith('}'):
            content = content[1:-1]  # Remove outer { and }

        # Split by }, { to get rows
        rows = re.split(r'\}\s*,\s*\{', content)

        for row in rows:
            # Clean up the row
            row = row.strip().strip('{}')
            # Split by comma and convert to integers
            values = [int(x.strip()) for x in row.split(',')]
            matrix.append(values)

    # Check if it's comma-separated or space-separated
    elif ',' in content or '\n' in content:
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue
            # Try comma-separated first
            if ',' in line:
                values = [int(x.strip()) for x in line.split(',')]
            else:
                # Space-separated
                values = [int(x.strip()) for x in line.split()]
            matrix.append(values)

    return matrix


def standard_multiply(A, B):
    """Standard matrix multiplication algorithm O(n^3)"""
    n = len(A)
    C = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    return C


def add_matrices(A, B):
    """Add two matrices"""
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def subtract_matrices(A, B):
    """Subtract two matrices"""
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def strassen_multiply(A, B, threshold=64):
    """
    Strassen's algorithm for matrix multiplication O(n^2.807)
    Uses standard multiplication for matrices smaller than threshold
    """
    n = len(A)

    # Base case: use standard multiplication for small matrices
    if n <= threshold:
        return standard_multiply(A, B)

    # Pad to next power of 2 if necessary
    next_pow2 = 1
    while next_pow2 < n:
        next_pow2 *= 2

    if next_pow2 != n:
        # Pad matrices
        A_padded = [[0 for _ in range(next_pow2)] for _ in range(next_pow2)]
        B_padded = [[0 for _ in range(next_pow2)] for _ in range(next_pow2)]

        for i in range(n):
            for j in range(n):
                A_padded[i][j] = A[i][j]
                B_padded[i][j] = B[i][j]

        C_padded = strassen_multiply_recursive(A_padded, B_padded, threshold)

        # Extract the result
        C = [[C_padded[i][j] for j in range(n)] for i in range(n)]
        return C
    else:
        return strassen_multiply_recursive(A, B, threshold)


def strassen_multiply_recursive(A, B, threshold):
    """Recursive implementation of Strassen's algorithm"""
    n = len(A)

    # Base case
    if n <= threshold:
        return standard_multiply(A, B)

    # Divide matrices into quadrants
    mid = n // 2

    # Split A into quadrants
    A11 = [[A[i][j] for j in range(mid)] for i in range(mid)]
    A12 = [[A[i][j] for j in range(mid, n)] for i in range(mid)]
    A21 = [[A[i][j] for j in range(mid)] for i in range(mid, n)]
    A22 = [[A[i][j] for j in range(mid, n)] for i in range(mid, n)]

    # Split B into quadrants
    B11 = [[B[i][j] for j in range(mid)] for i in range(mid)]
    B12 = [[B[i][j] for j in range(mid, n)] for i in range(mid)]
    B21 = [[B[i][j] for j in range(mid)] for i in range(mid, n)]
    B22 = [[B[i][j] for j in range(mid, n)] for i in range(mid, n)]

    # Compute the 7 products using Strassen's formulas
    M1 = strassen_multiply_recursive(add_matrices(A11, A22), add_matrices(B11, B22), threshold)
    M2 = strassen_multiply_recursive(add_matrices(A21, A22), B11, threshold)
    M3 = strassen_multiply_recursive(A11, subtract_matrices(B12, B22), threshold)
    M4 = strassen_multiply_recursive(A22, subtract_matrices(B21, B11), threshold)
    M5 = strassen_multiply_recursive(add_matrices(A11, A12), B22, threshold)
    M6 = strassen_multiply_recursive(subtract_matrices(A21, A11), add_matrices(B11, B12), threshold)
    M7 = strassen_multiply_recursive(subtract_matrices(A12, A22), add_matrices(B21, B22), threshold)

    # Compute result quadrants
    C11 = add_matrices(subtract_matrices(add_matrices(M1, M4), M5), M7)
    C12 = add_matrices(M3, M5)
    C21 = add_matrices(M2, M4)
    C22 = add_matrices(subtract_matrices(add_matrices(M1, M3), M2), M6)

    # Combine quadrants into result matrix
    C = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(mid):
        for j in range(mid):
            C[i][j] = C11[i][j]
            C[i][j + mid] = C12[i][j]
            C[i + mid][j] = C21[i][j]
            C[i + mid][j + mid] = C22[i][j]

    return C


def sum_matrix_entries(matrix):
    """Calculate the sum of all entries in a matrix"""
    return sum(sum(row) for row in matrix)


def print_matrix(matrix, name="Matrix", max_display=10):
    """Pretty print a matrix"""
    n = len(matrix)
    print(f"\n{name} ({n}x{n}):")

    if n <= max_display:
        for row in matrix:
            print([f"{x:6}" for x in row])
    else:
        print(f"  (Matrix too large to display - {n}x{n})")


def process_matrix_files():
    """Process all matrix files in the current directory"""
    # Use current directory (where the script is run from)
    uploads_dir = "."

    # Get all .txt files in current directory
    files = []
    if os.path.exists(uploads_dir):
        files = sorted(
            [f for f in os.listdir(uploads_dir) if f.endswith('.txt') and os.path.isfile(os.path.join(uploads_dir, f))])

    if not files:
        print("No .txt files found in current directory.")
        print("Please make sure your matrix files (*.txt) are in the same directory as this script.")
        return

    print("=" * 80)
    print("MATRIX MULTIPLICATION - BATCH PROCESSOR")
    print("=" * 80)
    print(f"\nFound {len(files)} .txt file(s) in current directory:")
    for f in files:
        print(f"  - {f}")

    # Process files in pairs (assuming they come in A, B pairs)
    results = []

    for i in range(0, len(files), 2):
        if i + 1 >= len(files):
            print(f"\n⚠ Warning: File {files[i]} has no pair. Skipping.")
            break

        file_a = files[i]
        file_b = files[i + 1]

        print("\n" + "=" * 80)
        print(f"PROCESSING PAIR {i // 2 + 1}: {file_a} × {file_b}")
        print("=" * 80)

        try:
            # Read matrices
            A = read_matrix_from_file(os.path.join(uploads_dir, file_a))
            B = read_matrix_from_file(os.path.join(uploads_dir, file_b))

            n_a = len(A)
            n_b = len(B)

            print(f"\nMatrix A: {n_a}x{len(A[0])} from {file_a}")
            print(f"Matrix B: {n_b}x{len(B[0])} from {file_b}")

            # Verify matrices are square and same size
            if n_a != len(A[0]) or n_b != len(B[0]):
                print("❌ Error: Matrices must be square!")
                continue

            if n_a != n_b:
                print("❌ Error: Matrices must be the same size!")
                continue

            print_matrix(A, "Matrix A", max_display=10)
            print_matrix(B, "Matrix B", max_display=10)

            # Multiply using standard algorithm
            print("\n" + "-" * 80)
            print("Computing with STANDARD ALGORITHM...")
            C_standard = standard_multiply(A, B)
            sum_standard = sum_matrix_entries(C_standard)
            print(f"✓ Standard algorithm complete")

            # Multiply using Strassen's algorithm
            print("\nComputing with STRASSEN'S ALGORITHM...")
            C_strassen = strassen_multiply(A, B, threshold=64)
            sum_strassen = sum_matrix_entries(C_strassen)
            print(f"✓ Strassen's algorithm complete")

            # Display results
            print_matrix(C_standard, "Result C = A × B", max_display=10)

            # Verify both methods give the same result
            if C_standard == C_strassen:
                print("\n✓ Both algorithms produce identical results!")
            else:
                print("\n❌ Warning: Results differ!")

            print(f"\n{'=' * 80}")
            print(f"SUM OF ALL ENTRIES: {sum_standard}")
            print(f"{'=' * 80}")

            results.append({
                'pair': i // 2 + 1,
                'file_a': file_a,
                'file_b': file_b,
                'size': n_a,
                'sum': sum_standard
            })

        except Exception as e:
            print(f"\n❌ Error processing {file_a} and {file_b}: {str(e)}")
            import traceback
            traceback.print_exc()

    # Summary
    if results:
        print("\n" + "=" * 80)
        print("SUMMARY OF ALL RESULTS")
        print("=" * 80)
        for r in results:
            print(f"Pair {r['pair']}: {r['file_a']} × {r['file_b']} ({r['size']}x{r['size']}) → Sum = {r['sum']}")
        print("=" * 80)


if __name__ == "__main__":
    process_matrix_files()