#Section-c : Numpy Coding

import numpy as np

# C1
gold_field = np.random.randint(1, 10, size=(7,7))
location = np.random.randint(7, size=(5,2))
print(gold_field)
print(location)
total_gold = 0
for i in range(len(location)):
    row = location[i][0]
    columns = location[i][1]
    total_gold+= gold_field[row,columns]

print(total_gold)

# I couldn't come up with fancy indexing i did what i know best
    
#C2
prices = np.array([[499,1299,250,899]])
quantities = np.array([[2,1,5,3]])
#a
line_total = prices*quantities
print(line_total)

#b
print(line_total*18/100)

#c
grand_total = np.sum(line_total)
print(np.round(grand_total,2))

#C3
def self_add(a,b):
    total = []
    if len(a) == len(b):
        for i in range(len(a)):
            total.append(a[i]+b[i])
        return total
    else:
        return None

a = [2,3,5,6]
b = [4,5,2,-8,5]
print(self_add(a,b))
    
            