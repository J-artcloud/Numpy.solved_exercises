#conditional selections
import numpy as np
arr = np.arange(1,21)
print(arr[arr % 3 == 0])