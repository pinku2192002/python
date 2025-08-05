# Given values
a = 2
b = 3
c = 4

# Expression: ((a)^b)^c
result = (a ** b) ** c

# Print the result
print("Result:", result)
# Given values
a = 2
b = 3
c = 4

# Expression: (a)^(b+c) + ((b+c)*c)^(a/b)
part1 = a ** (b + c)
part2 = ((b + c) * c) ** (a / b)

# Final result
result = part1 + part2

# Print the result
print("Result:", result)
a = 2
b = 3
c = 4
d = 6

result = a // b // c // d
print("Result:", result)
a = 2
b = 3

result = (-a + b) * (a - b)
print("Result:", result)
a = 2
b = 3

# Method 1: Direct square
result = (a + b) ** 2

# OR using identity
# result = a**2 + 2*a*b + b**2

print("Result:", result)




