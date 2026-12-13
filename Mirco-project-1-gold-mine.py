#Mirco-project 1:
'''
After binge watching the discovery channel, you ditch your job as a trial lawyer to become a gold miner.
you decide to prospect five locations underneath a 7x7 grid of land. how much gold do you uncover at each location
'''
import numpy as np
def gold():
    #creating a 7x7 gold
    gold_field = np.random.randint(1,10,size=(7,7))
    print(gold_field)
    #creating 5 locations -> this location needs to be as indices for 7x7
    location = np.random.randint(7,size=(5,2))
    print(location)
    collection = []
    for i in range(len(location)):
        row = location[i][0]
        column = location[i][1]
        
        collection.append(gold_field[row,column])
    print(collection)
    print('Total gold collected:',sum(collection))
        
gold()
    