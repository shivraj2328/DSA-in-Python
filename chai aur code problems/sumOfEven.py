number = int(input("Enter a limit number"))

total = 0

for i in range(0,number+1,2):
    total = total + i

print("Sum of all even numbers from 1 to n: ", total)