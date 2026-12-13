import numpy as np

print('created zeros array')
#ZEROS
print(np.zeros(shape=(0))) # created 1D - zero array
print(np.zeros(shape=(3,2))) # created 2D - zero array
print(np.zeros(shape = (3,2,2))) # created 3D - zero array

print('created ones array')
#ONES
print(np.ones(shape=(0))) # created 1D - ones array
print(np.ones(shape=(3,2))) # created 2D - ones array
print(np.ones(shape = (3,2,2))) # created 3D - ones array

#full
print('create an singular value(integer) array')
print(np.full((3),4)) # created 1D array
print(np.full((3,3),4)) # created 2D array
print(np.full((3,2,2),4)) # created 3D array

print("fulling the array with string")
print(np.full((3,3),"arshad"))

#arange
print(np.arange(10)) #-> its starts from 0 to 10(exclude it) 
print(np.arange(10,20)) # -> giving a particular range 10 to 20(exclude it)
print(np.arange(0,10,2,)) # -> start, stop, step

#random
print(np.random.randint(10,size=(3,3))) # -> elements will start from 0 to 10(excluding) and will fill inside the given shape array.
print(np.random.randint(10,100,size=(5,5))) # -> elements will start from given range (excluding last value) and will fill inside the given shape array



