odd = int(input("enter a number : "))

sum = 0

for i in range(1,odd+1):
    digit = odd % 10
    if odd%2!=0:
        sum = sum + digit
    odd = odd//10

print(sum)