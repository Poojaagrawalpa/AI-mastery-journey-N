import numpy as np

# 1. Create a structured array and sort by age
dtype1 = [('name', 'U10'), ('age', 'i4'), ('weight', 'f4')]
data1 = [('Alice', 25, 55.5), ('Bob', 20, 72.3), ('Charlie', 30, 68.0)]
struct_arr = np.array(data1, dtype=dtype1)
print("Original Structured Array:\n", struct_arr)
sorted_arr = np.sort(struct_arr, order='age')
print("Sorted by Age:\n", sorted_arr)
print("-" * 40)

# 2. Compute Euclidean distance between each pair of points
dtype2 = [('x', 'i4'), ('y', 'i4')]
points_data = [(1, 2), (4, 6), (2, 8)]
points = np.array(points_data, dtype=dtype2)
print("Points:\n", points)

# Calculate distances between all pairs
for i in range(len(points)):
    for j in range(i + 1, len(points)):
        p1 = np.array([points[i]['x'], points[i]['y']])
        p2 = np.array([points[j]['x'], points[j]['y']])
        dist = np.linalg.norm(p1 - p2)
        print(f"Distance between Point {i} and Point {j}: {dist:.2f}")