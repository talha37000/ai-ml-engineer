import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 10, 1)
y = x ** 2
z = np.sin(x)

plt.figure(figsize=(8, 5))


plt.plot(x, y, label="x squared", color='blue', marker='o')


plt.scatter(x, z, label="sin(x)", color='red')


labels = ['A', 'B', 'C', 'D']
values = [10, 15, 7, 12]
plt.bar(labels, values, color='green', alpha=0.6)

plt.title("Matplotlib Basics")
plt.xlabel("X-axis")
plt.ylabel("Y-axis / Values")
plt.legend()
plt.show()
