import matplotlib.pyplot as plt
import numpy as np

volt = np.array([0, 20, 30, 40])
current = np.array([14, 10, 5, 1])

plt.grid(axis="both")

plt.plot(volt, current, marker=".", markersize=30, markerfacecolor="#FFFF00", markeredgecolor="red",
        linestyle="dotted")

#plt.bar(volt, current)
#plt.pie(volt)
plt.scatter(volt, current)

plt.title("PV Curve")
plt.xlabel("volt")
plt.ylabel("current")

plt.show()