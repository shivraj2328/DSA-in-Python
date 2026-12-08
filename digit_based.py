# Extraction of digits from a number

num = 5689
while num>0:
    last = num%10
    print(last)
    num = num // 10 #OP 9 8 6 5


# Counting digits of number
num = 78906
count = 0
while num>0:
    count+=1
    num = num //10
print(count)

# Counting digits using log
import math

num = 5689
digits = math.floor(math.log10(num)) + 1
print(digits)  # Output: 4
