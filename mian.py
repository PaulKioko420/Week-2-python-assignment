#empty list
my_list = []

#append to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#insert 15 at position 2
my_list[1] = 15
print(my_list)


my_list2 = [50, 60, 70]

#extend my list
combined = my_list + my_list2
print(combined)

#remove last element from my list
my_list.pop()
print(my_list)

#sort in ascending order
my_list.sort()
print(my_list)

#print index of value 30 in my_list
position = my_list.index(30)
print(position)