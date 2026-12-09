
numbers = [1,-2,3,-4,5,-6,7,-8,9,-10]
# print(type(numbers))

positive_count=0
for n in numbers:
    if n > 0:
        positive_count+=1
print(positive_count)