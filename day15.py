import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

fig, axs = plt.subplots(2, 2, figsize=(10, 8))


axs[0, 0].plot(x, y1, label="sin(x)")
axs[0, 0].set_title("Sin Line Plot")
axs[0, 0].legend()


axs[0, 1].plot(x, y2, 'r--', label="cos(x)")
axs[0, 1].set_title("Cos Line Plot")
axs[0, 1].legend()


axs[1, 0].scatter(x, y1*y2, color='purple')
axs[1, 0].set_title("Scatter Plot")


labels = ['A', 'B', 'C', 'D']
values = [5, 7, 3, 8]
axs[1, 1].bar(labels, values, color='orange')
axs[1, 1].set_title("Bar Plot")

plt.tight_layout()
plt.savefig("advanced_plot.png")
plt.show()
