# start with an empty list
my_list = []

# add some numbers
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# put 15 in the second spot
my_list.insert(1, 15)

# add more numbers at the end
my_list.extend([50, 60, 70])

# remove the last number
my_list.pop()

# sort from smallest to biggest
my_list.sort()

# find where 30 is
print("30 is at position:", my_list.index(30))

# show the final list
print("Final list:", my_list)
