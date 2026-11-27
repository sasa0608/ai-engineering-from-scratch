a = [1, 2, 3]
b = [4, 5, 10]
dot = sum(x * y for x, y in zip(a, b))
print("a:", a)
print("b:", b)
print("dot:", dot)