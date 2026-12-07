# Given a 1D NumPy array arr=np.array([1,2,3,4,5,6,7,8,9,10]) replace all odd number with -1 without modifying the even numbers and print the updated array 
# import numpy as np 
# arr = np.array([1,2,3,4,5,6,7,8,9,10])

# for i in range(0,len(arr),2):
#     arr[i]=-1
# print(arr)





# Given array of integer arr of size N, return second largest distinct element in the array. If a second largest element does not exist or the array has fewer than two elements return -1

# import numpy as np
# arr = np.array([12,35,1,10,34,1])
# lar = 0
# for i in range(len(arr)):
#     if lar<arr[i]:
#         lar=arr[i]
# arr = np.delete(arr,arr[lar])
# print(arr)


## To extract digits from a number:
# import numpy as np
# n = 5738
# arr = np.array([],dtype=int)
# while n>0:
#     a = n%10
#     arr = np.append(arr,a)
#     print(a)
#     n = n//10

# print(arr)

n = 5338
count = 0
while n>0:
    last = n%10
    count+=1
    print(last)
    n = n//10
print("count: ",count)

