#statistical operations
import numpy as np

arr =  np.random.rand(100) # or use np.random.uniform(low = 0,high=1,size = 100)
print(np.mean(arr))
print(np.std(arr))
print(np.max(arr))