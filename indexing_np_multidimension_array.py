import numpy as np
# indexing and modification of elements

matrix = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
    ])

print(matrix[0][2]) #-> array[list index][element index]

tensor = np.array([
    [[1,2],
     [2,1]],
    
    [[3,1],
     [1,3]]
    ])
print(tensor[0][0][1]) # -> array[matrix index][list inside matrix index][element index]

# lets hold tensor and work on matrix there is an method matrix(row indices, column indices)  to access the element
#            0  1  2
#matrix = 0[[5,10,15],
#         1 [20,25,30],
#         2 [35,40,45]]
# this values exist as indexies to get exact elements from 2D - array

matrix2 = np.array(
    [[5,10,15],
    [20,25,30],
    [35,40,45]])

print(matrix2[0,0]) # -> row = 0 and column = 0
print(matrix2[2,1]) # -> row = 2 and column = 1

# ROW : to gain specific row we do this method
print(matrix2[2])

# Modification of elements
# modifying indices wise
matrix2[1,1] = 50
print(matrix2)

#modifying row wise
matrix2[2] = matrix2[0]
print(matrix2)

# 


