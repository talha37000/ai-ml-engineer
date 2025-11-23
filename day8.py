import numpy as np

arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([[10, 20, 30], [40, 50, 60]])

zeros_arr = np.zeros((3, 3))
ones_arr = np.ones((2, 4))
full_arr = np.full((3, 3), 7)
rand_arr = np.random.rand(3, 4)
rand_int_arr = np.random.randint(1, 100, size=(5, 5))

shape_arr = arr2.shape
dimension_arr = arr2.ndim
size_arr = arr2.size
dtype_arr = arr2.dtype

slice1 = arr2[0, :]
slice2 = arr2[:, 1]
slice3 = arr2[1, 1]

update_arr = np.array([5, 10, 15, 20, 25])
update_arr[2] = 99
update_arr[1:4] = [11, 22, 33]

reshape_arr = np.arange(1, 13).reshape(3, 4)
vstack_arr = np.vstack([np.array([1, 2, 3]), np.array([4, 5, 6])])
hstack_arr = np.hstack([np.array([1, 2, 3]), np.array([4, 5, 6])])

math_arr1 = np.array([1, 2, 3, 4])
math_arr2 = np.array([10, 20, 30, 40])
add_arr = math_arr1 + math_arr2
mul_arr = math_arr1 * 3
sqrt_arr = np.sqrt(math_arr1)
exp_arr = np.exp(math_arr1)

stats_arr = np.random.randint(1, 50, size=(6, 6))
mean_val = np.mean(stats_arr)
median_val = np.median(stats_arr)
std_val = np.std(stats_arr)
min_val = np.min(stats_arr)
max_val = np.max(stats_arr)

lin_alg_arr = np.array([[1, 2], [3, 4]])
det_val = np.linalg.det(lin_alg_arr)
eig_val = np.linalg.eig(lin_alg_arr)
inv_val = np.linalg.inv(lin_alg_arr)

file_data = np.genfromtxt("sample_array.csv", delimiter=",", skip_header=1)
file_data_clean = file_data[~np.isnan(file_data).any(axis=1)]

mask = file_data_clean[:, 1] > 50
filtered_data = file_data_clean[mask]

print("Array Created:", arr1)
print("2D Array:", arr2)
print("Zeros:", zeros_arr)
print("Random Int Array:", rand_int_arr)
print("Slice Example:", slice1)
print("Reshaped:", reshape_arr)
print("Add:", add_arr)
print("Mean:", mean_val)
print("Filtered Data:", filtered_data)
