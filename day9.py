import numpy as np


a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])


add = a + b
sub = b - a
mul = a * b
div = b / a


A = np.array([[1], [2], [3]])
B = np.array([10, 20, 30])
broadcast_add = A + B
broadcast_mul = A * B


arr = np.arange(12).reshape(3, 4)
arr_add_5 = arr + 5
arr_mul_2 = arr * 2


mean_val = np.mean(arr)
sum_val = np.sum(arr, axis=0)
row_sum = np.sum(arr, axis=1)
std_val = np.std(arr)


data = np.genfromtxt("sample_broadcast.csv", delimiter=",", skip_header=1)
filtered_rows = data[data[:, 2] > 80]  # filter rows where 3rd column > 80
mean_col2 = np.mean(data[:, 1])


mat = np.array([[2, 3], [5, 7]])
det = np.linalg.det(mat)
inv = np.linalg.inv(mat)
eig_vals, eig_vecs = np.linalg.eig(mat)

print("Add:", add)
print("Broadcast Add:\n", broadcast_add)
print("Mean of arr:", mean_val)
print("Filtered rows > 80 in 3rd column:\n", filtered_rows)
print("Determinant:", det)
print("Eigenvalues:", eig_vals)
