# Given a string, find the first non-repeated character
str = "HHeello Shaam"

for i in str:
    if str.count(i) == 1:
        print(i)
        break