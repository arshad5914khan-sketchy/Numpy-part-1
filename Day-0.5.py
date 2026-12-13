# MODULE 1: Foundations and Array Creation
# Topic - 1.1: what is Numpy
import numpy as np

# PRACTICE PROBLEM
# 1. Write a program that imports NumPy with the standard nickname and prints the sentence NumPy version: X where X is your installed version, all on one line of output.
print("numpy version:",np.__version__)

''' 2.A city recorded these daily temperatures in Celsius: [32.5, 28.0, 35.2, 30.8, 26.4].
Write a function to_fahrenheit(temps) that returns a new list of Fahrenheit values using a list comprehension (formula: F = C * 9/5 + 32). The function must also work correctly on an empty list [].'''

def to_fehrenheit(c_temps):
    f_temps = []
    for c in c_temps:
        f_temps.append(c*9/5+32)
    return f_temps

c_temps = [32.5, 28.0, 35.2, 30.8, 26.4]
print(to_fehrenheit(c_temps))

'''Problem 3: Edge-case average
Write a function safe_average(numbers) that returns the average of a list, but returns 0 if the list is empty (instead of crashing with a division error). Test it with [10, 20, 30] and [].'''
def safe_average(numbers):
    if len(numbers) > 0:
        return sum(numbers)/len(numbers)
    else:
        return 0

numbers = [1,2,3,4,5]
print(safe_average(numbers))

"""
Problem 4: Real-world data filtering
A shop's daily sales (in ₹) for a week: [1200, 850, 0, 2300, 1750, 0, 980].
Using only loops or list comprehensions (no NumPy yet), find:
a) the total sales,
b) the number of days with zero sales,
c) the average sales only on days when the shop actually sold something.
"""
# a. total sale
week = [1200, 850, 0, 2300, 1750, 0, 980]
print(sum(week))

# b. the number of days with zero sales,
no_sales = 0
for w in week:
    if w == 0:
        no_sales+=1

print("no.of days with zero sales:",no_sales)

#c. the average sales only on days when the shop actually sold something.
sold_days = [sales for sales in week if sales != 0]
print(sold_days)
print("Average sales on sold days:", sum(sold_days) / len(sold_days))

'''
Problem 5: Logical thinking
Given a list of integers, write a function second_largest(nums) that returns the second largest 
distinct value without using sort(), sorted(), or max() on the full list 
more than once. For example, [5, 9, 9, 3, 7] should return 7, not 9. 
Decide for yourself what to return if there is no second distinct value (such as [4, 4, 4]), and be ready to explain your choice.
'''

def second_largest(nums):
    largest = None
    second = None

    for n in nums:
        if largest is None or n > largest:
            second = largest
            largest = n

        elif n != largest and (second is None or n > second):
            second = n

    return second


numbers = [5, 9, 9, 3, 7]
print(second_largest(numbers))

# TOPIC - 1.2 
import numpy as np

marks_list = [85, 90, 78, 92]
marks_arr = np.array(marks_list)

a = [1,2,3]
print(a*3) # this is going to multiple the list [1,2,3,1,2,3,1,2,3] instead of elements inside.
print(a+a) # similar to multipling the list
print(a[1]*2) # if we want to multiple elements we need indexing or for loop.

b = np.array(a)
print(b*10) # [1,2,3]*10 = [10,20,30] operations are do element wise and doesn't require for loop or indexing
print(b+b) # [1,2,3]+[1,2,3] = [2,4,6]

# Numpy array also have same data type even after the conversion there is no error rather an conversion of data types in elements lst

# Practice problems of Topic - 1.2
# Problem 1: Behavior check
# Take the marks [72, 88, 95, 60, 79] as both a list and a NumPy array. Print marks * 2 for each, and add a comment explaining in your own words why the two outputs differ.
list = [72, 88, 95, 60, 79]
array = np.array(list)

print(list*2) # we are doing operations on entire list rather than elements and we have use indexing / for..loop for that but ndarray beg to differ.
print(array*2) # with ndarray we can do operations on array with causing much memory and more effectively faster.

# 3. Before running anything, write down what you think each line prints. Then run it and compare:
print(np.array([1, 2, 3.0])) # beacuse of 3.0(float) ndarray turns other elements into float 
print(np.array([True, 2, 3])) # we know True = 1 and False = 0 so booleans converted to int
print(np.array([1, "2", 3])) # because of "2"(string) ndarray() convert elements to strings

'''
Problem 4: Real-world billing
A shop sells 4 items with prices (in ₹) [499, 1299, 250, 899] and quantities [2, 1, 5, 3].
a) Compute the line total for each item using NumPy arrays (price times quantity).
b) Add 18% GST to each line total.
c) Compute the grand total with Python's built-in sum().
d) Solve (a) again with plain lists and a loop or comprehension, and print both results to confirm they match.
'''
# a.
items = np.array([499, 1299, 250, 899])
quantity = np.array([2, 1, 5, 3])
total = items*quantity
print(total)

#b.
print(total*18/100)

# c.
grandtotal = sum(total)
print(grandtotal)

#d 
item1 = [499, 1299, 250, 899]
quantity1 = [2, 1, 5, 3]
total1 = []
if len(item1) == len(quantity1):
    for i in range(0,len(item1)):
        total1.append(item1[i]*quantity1[i])

print(total1)

'''
Problem 5: Logical thinking
Write a function safe_add(a, b) that takes two Python lists of numbers and returns their element-wise sum as a NumPy array. If the lists have different lengths, return None instead of crashing. Test it with:

[1, 2, 3] and [10, 20, 30]
[1, 2, 3] and [10, 20]
[] and []
'''
def safe_add(a,b):
    if len(a) == len(b):
        return a+b
    else:
        return None

print(safe_add(np.array([1, 2, 3]),np.array([10, 20, 30])))
print(safe_add(np.array([1, 2, 3]),np.array([10, 20,])))
print(safe_add(np.array([]),np.array([])))

# TOPIC - 1.3 TO 1.6
#TOPIC - 1.3 : Dimensions (Scalars, Vectors, Matrices, Tensors)

import numpy as np
scalars = np.array(34)  # 0D
vector = np.array([1, 2, 4])  # 1D
matrix = np.array([
    [1, 2, 5],
    [2, 5, 1]
])  # 2D
Tensor = np.array([
    [
        [1, 2],
        [2, 1]
    ],
    [
        [3, 1],
        [1, 3]
    ]
])  # 3D
for names, arr in [
    ('scalar', scalars),
    ('vector', vector),
    ('matrix', matrix),
    ('tensor', Tensor)
]:
    print(names, "-> dimensions:", arr.ndim, "| shape:", arr.shape)

'''
for x in list -> One complete item
for x, y in list -> Two unpacked values
for i, x in enumerate(list)	-> Index and value
for x, y in zip(a, b) -> Corresponding values from two lists
for k, v in dict.items() -> Dictionary key and value
'''

# Axis : this is one of the most important concepts in NumPy. Once you understand axis 0 and axis 1, operations like sum(), mean(), max(), and concatenate() will become much easier.
# Axis 0 : means the operation moves down the rows, working column by column.
# Axis 1 : means the operation moves across the columns, working row by row.
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(np.sum(arr, axis=0));
print(np.sum(arr, axis=1));

# Topic - 1.4: Creating Arrays
print(np.zeros(5))
print(np.zeros((2, 3)))
print(np.ones((2, 2)))
print(np.full((2, 3), 7))

print(np.arange(0,10,2))
print(np.arange(10,0,-2))