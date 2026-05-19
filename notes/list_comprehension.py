"""List comprehension"""

numbers_1 = [1,2,3,4,5,10,11,12,13,4,15]
numbers_2 = [12,2,3,4,59,10,11,19,13,14,15]
similarity = [int(num) for num in numbers_1 if num in numbers_2]

print(similarity)


