'''
BroadCasting
'''
import numpy as np
arr1 = np.array([1,2,3])
print(arr1*10)

# what's actually happening is
'''
arr1 = [1,2,3]
variable = [10,10,10]
answer = arr1*variable
this is what actually happening under the hood
let's try with 2D
'''

arr2 = np.array([
    [[1,2,3],
     [4,5,6]]
    ])

print(arr2*10) # => [[10,20,30],[40,50,60]]
# what if we multiple with an 1D array.

print(arr2+[1,2,3])
'''
arr2 = [[1,2,3],
       [4,5,6]]
variable = [1,2,3] but this is how the operation works
=> variable = [[1,2,3],
               [1,2,3]]
               
answer = arr2+variable
'''

# This process is called Broadcasting. but sometimes broadcasting doesn't work

#Example
# print(arr2+[1,2]) => i get a valueError => Due to incompatible dimensions
# arr2 = shape(2,3) != variable = shape(1,2)

# Broadcasting Rules
'''
we want to operater on A and B
-> Moving backwards from the last dimension of each array, we check if their dimensions are compatible.
-> dimensions are compatible if they are equal or either of them is one.
-> if all of A's dimensions are compatible with B's dimensions or vice-versa, they are compatible arrays
'''
arr3 = np.ones(shape=(3,2))
arr4 = np.ones(shape=(2,3))
print(arr3)
print(arr4)
#print(arr3+arr4)

arr5 = np.full((3,1),7)
arr6 = np.full((1,4),3)
print(arr5+arr6,end=" ")





