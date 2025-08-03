import numpy as np
import matplotlib.pyplot as plt

x = ['C++', 'Java', 'Python', 'JavaScript', 'Ruby', 'PHP']
y = [20, 15, 30, 25, 10, 5]

years = [2006 + x for x in range(16)]
weights = [80, 82, 85, 87, 90, 92, 95, 98, 100, 102, 105, 107, 110, 112, 115, 118]

# plt.scatter(X_data, y_data, c="#0f0", marker='*', s=150, alpha=0.2)
# plt.show()

plt.bar(x, y, color='red',align="edge")
plt.show()