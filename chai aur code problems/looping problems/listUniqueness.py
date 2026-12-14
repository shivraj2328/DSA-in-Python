# Check if all elements in list are unique. If duplicate is found, exit the loop and print the duplicate.

items = ["apple","banana","orange","apple","mango"]
seen = set()
for i in items:
    if i in seen:
        print(f"duplicate found: {i}")
        break
    seen.add(i)
else:
    print("All elements are unique")
