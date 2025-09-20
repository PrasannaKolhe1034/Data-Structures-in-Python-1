lst=['Apple', 'Banana', 'Mango', 'Pear', 'Guava']

print("The length of the list is", len(lst))
print("First element", lst[0])
print("First element", lst[-1])

lst.append('Papaya')
print("When Papaya is added to the list: ", lst)

lst.remove('Guava')
print("When Guava is removed from the list: ", lst)

lst.sort()
print("The sorted list: ", lst)

lst.pop(1)
print("When Banana is poppeed from the list: ", lst)

lst.reverse()
print("The reversed list:", lst)

lst= lst[:4]
print("The sliced list: ", lst)

print("Multiplication on list: ", lst*2)

lst.clear()
print("The cleared list: ", lst)
