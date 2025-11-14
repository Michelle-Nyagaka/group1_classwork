#Tuple Questions
#1. Write a Python program to replace the last value of tuples in a list.

data = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

# Replace the last value in each tuple with 100
result = []
for t in data:
   new_tuple = t[:-1] + (100,) 
   result.append(new_tuple)     

print(result)


#2. Write a Python program to remove an empty tuple(s) from a list of tuples.

sample_data = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d',)]

# Remove empty tuples
result = []
for t in sample_data:
    if t != ():
        result.append(t)

print(result)
#3. Write a Python program to sort a tuple by its float element.
#Sample data: [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]

# Sort by the second element (as float)
result = sorted(data, key=lambda x: float(x[1]), reverse=True)

print(result)

#4. Write a Python program to convert a given tuple of positive integers into an integer.
#Original tuple:(1, 2, 3)
#Convert the said tuple of positive integers into an integer:123
#Original tuple:(10, 20, 40, 5, 70)
#Convert the said tuple of positive integers into an integer:102040570


t1 = (1, 2, 3)
t2 = (10, 20, 40, 5, 70)

def convert (t):
    return int(''.join(map(str, t)))

print(convert(t1))  
print(convert(t2))  


#5. Write a Python program to compute the sum of all the elements of each tuple stored inside a list of tuples.
#Original list of tuples:[(1, 2), (2, 3), (3, 4)]
#Sum of all the elements of each tuple stored inside the said list of tuples:[3, 5, 7]
#Original list of tuples:[(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]
#Sum of all the elements of each tuple stored inside the said list of tuples:[9, -1, 7, 8]

data1 = [(1, 2), (2, 3), (3, 4)]
data2 = [(1, 2, 6), (2, 3, -6), (3, 4), (2, 2, 2, 2)]

result1 = [sum(t) for t in data1]
result2 = [sum(t) for t in data2]

print(result1)  
print(result2)  


#6. Write a Python program to calculate the average value of the numbers in a given tuple of tuples.
#Original Tuple:((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
#Average value of the numbers of the said tuple of tuples:[30.5, 34.25, 27.0, 23.25]
#Original Tuple:((1, 1, -5), (30, -15, 56), (81, -60, -39), (-10, 2, 3))
# Average value of the numbers of the said tuple of tuples:[25.5, -18.0, 3.75]

data1 = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
data2 = ((1, 1, -5), (30, -15, 56), (81, -60, -39), (-10, 2, 3))

# Transpose tuples using zip(*...) and compute averages
avg1 = [sum(x)/len(x) for x in zip(*data1)]
avg2 = [sum(x)/len(x) for x in zip(*data2)]

print(avg1)  
print(avg2)