import numpy as np

print("1. ARRAY CREATION")

a = np.array([1, 2, 3])
b = np.array([[1, 2], [3, 4]])

print("1D Array:", a)
print("2D Array:\n", b)

zeros = np.zeros((2, 2))
ones = np.ones((2, 2))
arange_arr = np.arange(0, 10, 2)
linspace_arr = np.linspace(0, 1, 5)

print("Zeros:\n", zeros)
print("Ones:\n", ones)
print("Arange:", arange_arr)
print("Linspace:", linspace_arr)


# =========================================
print("2. ARRAY PROPERTIES")

arr = np.array([[1, 2, 3], [4, 5, 6]])

print("Shape:", arr.shape)
print("Dimensions:", arr.ndim)
print("Data Type:", arr.dtype)
print("Size:", arr.size)


# =========================================
print("3. INDEXING & SLICING")

arr = np.array([10, 20, 30, 40, 50])

print("Element:", arr[2])
print("Slice:", arr[1:4])
print("Last:", arr[-1])


# =========================================
print("4. ARRAY OPERATIONS")

x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

print("Addition:", x + y)
print("Multiplication:", x * y)
print("Power:", x ** 2)


# =========================================
print("5. STATISTICAL FUNCTIONS")

arr = np.array([10, 20, 30, 40, 50])

print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Max:", np.max(arr))
print("Min:", np.min(arr))
print("Standard Deviation:", np.std(arr))


# =========================================
print("6. RESHAPING ARRAYS")

arr = np.arange(6)
reshaped = arr.reshape(2, 3)

print("Original:", arr)
print("Reshaped:\n", reshaped)


# =========================================
print("7. VECTOR OPERATIONS (ALGEBRA)")

v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])

print("Vector Addition:", v1 + v2)
print("Scalar Multiplication:", 2 * v1)
print("Dot Product:", np.dot(v1, v2))


# =========================================
print("8. MATRIX OPERATIONS")

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrix Addition:\n", A + B)
print("Matrix Multiplication:\n", np.dot(A, B))


# =========================================
print("9. TRANSPOSE")

print("Transpose of A:\n", A.T)


# =========================================
print("10. DETERMINANT & INVERSE")

det = np.linalg.det(A)
inv = np.linalg.inv(A)

print("Determinant:", det)
print("Inverse:\n", inv)


# =========================================
print("11. SOLVING LINEAR EQUATIONS")


A = np.array([[2, 1],
              [1, 1]])

B = np.array([5, 3])

solution = np.linalg.solve(A, B)
print("Solution [x, y]:", solution)


# =========================================
print("12. BROADCASTING")

arr = np.array([1, 2, 3])
print("Add 10:", arr + 10)


# =========================================
print("13. RANDOM NUMBERS")

rand = np.random.rand(3, 3)
rand_int = np.random.randint(1, 10, (2, 2))

print("Random Float:\n", rand)
print("Random Int:\n", rand_int)


# =========================================
print("14. REAL-TIME EXAMPLE (STUDENT MARKS)")

marks = np.array([85, 90, 78, 92, 88])

print("Marks:", marks)
print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))
