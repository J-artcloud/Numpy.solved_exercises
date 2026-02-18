#indexing and slicing 
import numpy as np
arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])

print(arr[1,:]) #getting the second row
print(arr[:,2,None]) #getting the third column
print(arr[1,2]) #getting the elt 6
