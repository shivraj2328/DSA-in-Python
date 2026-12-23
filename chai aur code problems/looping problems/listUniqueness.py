# Check if all elements in list are unique. If duplicate is found, exit the loop and print the duplicate.

# items = ["banana","orange","apple","mango"]
# seen = set()
# for i in items:
#     if i in seen:
#         print(f"duplicate found: {i}")
#         break
#     seen.add(i)
# else:
#     print("All elements are unique")




























# fruits = []
# for i in range(5):
#     i = input("Enter a fruit name:")
#     fruits.append(i)

# print(fruits)
# seen = set()
# for i in fruits:
#     if i in seen:
#         print(f"duplicate found{i}")
#         break
#     seen.add(i)
# print(seen)











fruits = []
for _ in range(5):
    fruit = input("Enter a fruit name: ")
    fruits.append(fruit)

seen = set()
duplicates = set()

for fruit in fruits:
    if fruit in seen:
        duplicates.add(fruit)
    else:
        seen.add(fruit)

if duplicates:
    print("Duplicates found:", duplicates)
else:
    print("No duplicates found.")

print(seen)
