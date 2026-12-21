a = [4, 9, 2, 7, 5]

# 1. Sum
total = 0
for x in a:
    total = total + x
print("Sum:", total)

# 2. Maximum
b = a[0]
for i in range(len(a)):
    if a[i] > b:
        b = a[i]
print("Max:", b)

# 3. Reverse
r = []
for i in range(len(a) - 1, -1, -1):
    r.append(a[i])
print("Reverse:", r)