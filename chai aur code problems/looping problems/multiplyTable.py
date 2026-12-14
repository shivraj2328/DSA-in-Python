# Multiplication table for given number upto 10, but skip the fifth iteration.

num = 3
for i in range(1,11):
    if i == 5:
        continue
    mul = num*i
    
    print(mul)