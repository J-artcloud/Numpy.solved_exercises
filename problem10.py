#image Simulation
import numpy as np
arr = np.ones((5,5)) # or use np.full((5,5),1)
arr[1:4,1:4] = 0
print(arr)