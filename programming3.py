n = int(input("Enter a positive number: "))

if n <= 0:
    print("Please enter a positive number")
else:
    i = 1
    while i <= n:
        print(i)
        i += 1

# Output 1:
# Enter a positive number: -3
# Please enter a positive number

# Output 2:
# Enter a positive number: 6
# 1
# 2
# 3
# 4
# 5
# 6
