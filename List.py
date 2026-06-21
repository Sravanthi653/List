numbers=[]
for num in range(1,11):
    numbers.append(num)
print("After append:', numbers")
numbers.insert(0,0)
print("After insert:",numbers)
numbers.sort()
print("After sort:",numbers)