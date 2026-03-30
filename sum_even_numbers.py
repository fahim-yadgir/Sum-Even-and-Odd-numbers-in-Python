even = int(input("enter a number : "))

sum = 0

for i in range(1,even+1):
    digit = even % 10
    if even%2==0:
        sum = sum + digit

    even = even//10


print(sum)