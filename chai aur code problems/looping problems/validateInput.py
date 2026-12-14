# Keep asking the user for input until they enter a number between 1 and 10

while True:
    n = int(input("Enter a number: "))

    if 1<=n<=10:
        break

print(f"Valid input {n} received")