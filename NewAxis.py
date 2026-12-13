import numpy as np
arr1 = np.array([4,-1,5,1])
arr2 = np.array([1,5,-1])
print(arr1)
print(arr2)
# they are not compatible so we use newaxis to create a newdiminsion => 1D to 2D
# let's turn them into compaitables
print(arr1[:,np.newaxis]+arr2[np.newaxis,:])