import numpy as np

arr = np.array([1,2,9,5,10]) 
lar = 0
sec = 0

for i in range(len(arr)):
    if arr[i] > lar:
        lar = arr[i]

for i in range(len(arr)):
    if arr[i]>sec and arr[i]<lar:
        sec=arr[i]

print(sec)