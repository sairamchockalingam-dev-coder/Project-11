size = 5

for i in range(1, size + 1):
    print(" " * (size - i) * 2 + "* " * i)

print()

for i in range(size, 0, -1):
    print(" " * (size - i) * 2 + "* " * i)
