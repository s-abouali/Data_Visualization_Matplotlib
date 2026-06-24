import matplotlib.pyplot as plt
import numpy as np


months = np.array(["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])

values = np.array([120, 150, 170, 160, 180, 200,
          220, 210, 190, 230, 250, 240])

plt.figure(figsize=(10,5))
plt.plot(months, values, marker='o', linestyle='-', color='green')


plt.title("Sample Data for 2026")
plt.xlabel("Months")
plt.ylabel("Values")

plt.grid(True)
plt.show()


