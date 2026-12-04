# Array Module

# import array 
# val = array.array('i',[1,2,3,4,5])

# print(val)
#---------------------------------------------------------------------------------


# Printing using for loop in array module
# from array import * # To import all functions from array module

# val = array('i',[1,2,3,4,6]) # No need to write array.array as we already imported each function of array module

# for i in range(0,len(val)):
#     print(val[i], end = " ")
#---------------------------------------------------------------------------------




# Array Operations

# 1. len(): return count of elements of array

# from array import *

# arr = array('i',[1,3,5,2,4])

# print(len(arr)) #OP 5



#---------------------------------------------------------------------------------
# 2. typecode: returns typecode of array

# from array import *

# arr = array('u',['a','e','i','o','u'])

# print(arr.typecode)



#---------------------------------------------------------------------------------
# 3. reverse: reverses the array elements but need to iterate to display the array
 
# from array import *
# arr2 = array('i',[1,2,3,4,5,6])
# arr2.reverse()
# for i in arr2:
#     print(i, end= " ")




#-------------------------------------------------------------------------------
#4. Insertion:
# from array import *

# val = array('i',[1,2,3,4,5])
# val[2]= 6 #OP: [1,2,6,4,5]
# val.insert(3,7) #OP: [1,2,3,7,4,5]
# val.append(100) #OP: [1,2,3,4,5,100]
# print(val)




#-------------------------------------------------------------------------------
# 5. Copy old array to new array
# from array import *
# val = array('i',[1,2,3,4,5])
#  copyArray = array(val.typecode,(x for x in val))  #list comprehension

# copyArray = array(val.typecode,(x*2 for x in val)) #OP: [2,4,6,8,10]
# print(copyArray)




# 6. Deletion
from array import *
val = array('i',[1,2,3,4,5])
val.pop(3) #OP [1,2,3,5]
val.remove(2) #OP [1,3,5]
print(val)
