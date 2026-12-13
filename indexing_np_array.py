import numpy as np
#index & modifiying

first_array = np.array([1,2,3,4,5,6,7,8,9,10])
# individually print array element by indexing
print(first_array[0])
print(first_array[2])
print(first_array[7])
print(first_array[-3])

#using for...loop for the indexing
for i in range(len(first_array)):
    print(first_array[i],end=" ")
    
# fancy indexing : using multiple indexies to print elements
print(first_array[[0,2,4,6]])

#slicing : cutting the array in particular range -> [start:end:step]
print(first_array[2:8])
print(first_array[2:8:2]) #-> slicing while stepping values

print(first_array[:4]) #-> when start has nothing in it. it means slicing happens from (0) start:given value (4)
print(first_array[4:]) #-> when end has nothing in it. it means slicing happens from givenvalue(4): end(-1)

# modifiying the array with indexing
first_array[2] = 30
first_array[[4,6,8]] = [50,70,90]
print(first_array[2])
print(first_array)
