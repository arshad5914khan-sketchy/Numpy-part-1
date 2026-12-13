import numpy as np
# reshape : redesign the shapes and ndims of matrix
arr1 = np.array([1,2,3,4,5,6,7,8,9])
print(arr1.reshape((3,3)))
# order of reshaping : C (row wise reshaping) and F (column wise reshape)
print(arr1.reshape((3,3),order="C"))
'''
[[1 2 3] 
 [4 5 6]
 [7 8 9]]
'''
# the reshaped array is getting filled in horizontal way.


print(arr1.reshape((3,3),order="F"))
'''
[[1 4 7]
 [2 5 8]
 [3 6 9]]
'''
# the reshaped array is getting filled in vertical way.


print(arr1.reshape((3,3,1),order="F"))