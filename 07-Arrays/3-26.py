###
# Draws y = sin(x) for angle in range 0-360 degrees
#
import math
import matplotlib.pyplot as plt

angles_deg = list(range(0, 361))
y_values = [math.sin(math.radians(deg)) for deg in angles_deg]

plt.plot(angles_deg, y_values)
plt.title("y = sin(x)")
plt.xlabel("Angle (degrees)")
plt.ylabel("sin(x)")
plt.grid(True)
plt.show()
