import numpy as np


print("1. Scalar + Array")

arr = np.array([1, 2, 3])
result = arr + 5

print("Original Array:", arr)
print("After Adding 5:", result)


print("2. Array + Array (Same Shape)")

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Result:", a + b)


print("3. 2D Array + 1D Array")

A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([10, 20, 30])

print("Result:\n", A + B)


print("4. Column Broadcasting")

A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([[10],
              [20]])

print("Result:\n", A + B)


print("5. Broadcasting Rule Check")

A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([1, 2, 3])

print("Shapes:", A.shape, B.shape)
print("Result:\n", A * B)


print("6. Broadcasting Failure Example")

try:
    A = np.array([[1, 2],
                  [3, 4]])

    B = np.array([1, 2, 3])

    print(A + B)

except ValueError as e:
    print("Error:", e)
    
    
print("7. Real-Time Example")

image = np.array([[100, 150, 200],
                  [50, 75, 125]])

bright_image = image + 50

print("Original Image:\n", image)
print("Brightened Image:\n", bright_image)