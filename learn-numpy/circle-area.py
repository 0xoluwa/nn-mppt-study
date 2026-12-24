import numpy as np 

radii = np.array([1, 2, 3])

# Recall the area of a circle is Pi r squared

radii_squared = np.square(radii)

area = radii_squared * np.pi

print(area)
