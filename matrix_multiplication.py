def input_matrix(rows, columns, name):
    print(f"\nEnter Matrix {name}:")
    matrix = []
    for i in range(rows):
        print(f"Enter Row {i+1} elements:")
        row = list(map(int, input().split()))
        while len(row) != columns:  # to validate number of columns are constant
            print(f"Please enter exactly {columns} elements!")
            row = list(map(int, input(f"Enter Row {i+1} elements: ").split()))
        matrix.append(row)
    return matrix


def multiply_matrices(A, B, r1, c1, r2, c2):
    result = [[0 for m in range(c2)] for n in range(r1)]
    for i in range(r1):
        for j in range(c2):
            for k in range(c1):  # or r2
                result[i][j] += A[i][k] * B[k][j]
    return result


def display_matrix(matrix, name):
    print(f"\n{name}:")
    for row in matrix:
        print(row)


print("                 Matrix Multiplication Tool                 ")
print("------------------------------------------------------------")

r1 = int(input("\nEnter number of rows for Matrix A: "))
c1 = int(input("Enter number of columns for Matrix A: "))
A = input_matrix(r1, c1, "A")

r2 = int(input("\nEnter number of rows for Matrix B: "))
c2 = int(input("Enter number of columns for Matrix B: "))
B = input_matrix(r2, c2, "B")

if c1 != r2:
    print("\nMatrix multiplication not possible! (Columns of A must equal Rows of B)")
else:
    product = multiply_matrices(A, B, r1, c1, r2, c2)

    display_matrix(A, "Matrix A")
    display_matrix(B, "Matrix B")
    display_matrix(product, "Matrix A x B")
