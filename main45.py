import math

x = float(input())

if x - math.floor(x) >= 0.5:
    result = math.ceil(x)
else:
    result = math.floor(x)

print(result)