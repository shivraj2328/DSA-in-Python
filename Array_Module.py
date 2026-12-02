# Array Module

# import array 
# val = array.array('i',[1,2,3,4,5])

# print(val)

# Printing using for loop in array module
from array import * # To import all functions from array module

val = array('i',[1,2,3,4,6]) # No need to write array.array as we already imported each function of array module

for i in range(0,len(val)):
    print(val[i], "")
    