#Numpy Array Basics
import numpy as np

#0D - array
arr_0d = np.array(0)

print("0D-Array dimension:",arr_0d.ndim)
print("0D-Array rows and columns:",arr_0d.shape)
# print("length of array and type of array:",len(arr_0d), arr_0d.dtype) -> commenting out cuz its raising Typeerror
# for finding the type in numpy array we need dtype and we can't find exact length of array it only gives total list inside. we use size to find total elements inside the array
print("total no.of elements in array:", arr_0d.size)

# 1D - array
arr_1d = np.array(["1",'2','4','5'])

print("1D-Array dimension:",arr_1d.ndim)
print("1D-Array rows and columns:",arr_1d.shape)
print("length of array and type of array:",len(arr_1d), arr_1d.dtype)
# for finding the type in numpy array we need dtype and we can't find exact length of array it only gives total list inside. we use size to find total elements inside the array
print("total no.of elements in array:", arr_1d.size)


#2D - array - matrix
arr_2d = np.array([
    [10,20,30],
    [100,200,300]
    ])

print("2D-Array dimension:",arr_2d.ndim)
print("2D-Array rows and columns:",arr_2d.shape)
print("length of array and type of array:",len(arr_2d), arr_2d.dtype)
# for finding the type in numpy array we need dtype and we can't find exact length of array it only gives total list inside. we use size to find total elements inside the array
print("total no.of elements in array:", arr_2d.size)

#3D - array
arr_3d = np.array([
    [[2,4],
     [4,2]],
    
    [[3,6],
     [6,3]]
    ])

print("3D-Array dimension:",arr_3d.ndim)
print("3D-Array rows and columns and total blocks(matrices):",arr_3d.shape)
print("length of array and type of array:",len(arr_3d), arr_3d.dtype)
# for finding the type in numpy array we need dtype and we can't find exact length of array it only gives total list inside. we use size to find total elements inside the array
print("total no.of elements in array:", arr_3d.size)


# Conversion of elements due to variance in elements
conversion1 = np.array([1,3,9.5]) #-> all the elements(int) converted to float if float existed.
print(conversion1)

conversion2 = np.array([1,2,9.5,"arshad"]) # -> all the elements(int and float) converted to string. if string existed.
print(conversion2)

conversion3 = np.array([1,2,9.5,True,False]) #-> True,False are converted to 1 and 0
print(conversion3)

conversion4 = np.array([
    [1.2,3,23,5432],
    [1,2,3,2345]
    ]) #-> same conversions happen inside of the mutlilist array
print(conversion4)

conversion5 = np.array([
    [1.2,3,23,'5432',True],
    [1,2,3,2345,False]
    ]) # -> string > float > boolean : if there is string element all the elements(booleans,float) must convert to string
print(conversion5)