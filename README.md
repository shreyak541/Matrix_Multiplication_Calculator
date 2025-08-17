# Matrix Multiplication Tool

This Python script performs **matrix multiplication** on two user-defined matrices (if valid for multiplication).

---

## Formula Used

For two matrices **A (m × n)** and **B (n × p)**, their product **C (m × p)** is given by:

**Multiplication Formula:**  
C[i][j] = Σ (A[i][k] × B[k][j]) for k = 1 to n

---

## What It Does

- Accepts:
  - Rows and columns for **Matrix A**
  - Rows and columns for **Matrix B**
  - Elements of **Matrix A** and **Matrix B**
- Validates:
  - **Number of columns of A must equal number of rows of B**
- Calculates:
  - **Matrix A × B**
- Displays:
  - Matrix A  
  - Matrix B  
  - Product (A × B)

---

## How to Run

Save the script as `matrix_multiplication.py` and run:

```bash
python matrix_multiplication.py
